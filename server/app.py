"""Loopback-only local HTTP application with strict mutation semantics."""
from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path
import re
import secrets
import sqlite3
from urllib.parse import urlsplit

from flask import Flask, jsonify, request, send_file
from werkzeug.exceptions import HTTPException

from .db import ApiError, Database, default_data_dir, load_content
from .queues import select_queue, suggestions
from .adaptive import Study, load_practice

PAGES = {"index.html", "cours.html", "flashcards.html", "revision.html", *{f"td{i}.html" for i in range(1, 6)}}
ASSET_SUFFIXES = {".css", ".js", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".woff", ".woff2", ".ttf", ".ico"}


def create_app(project_root=None, data_dir=None, clock=None, testing=False, port=8765,
               fuzzing=True, fault_hook=None):
    root = Path(project_root or Path(__file__).resolve().parents[1]).resolve()
    content = load_content(root)
    fragments_path = root / "assets/learning/fragments.json"
    if not fragments_path.is_file():
        raise ValueError("Les fragments MathReact compilés sont absents. Construisez BACO avant de lancer l'application.")
    fragments = json.loads(fragments_path.read_text())
    if "items" in fragments and isinstance(fragments["items"], dict):
        fragments = fragments["items"]
    for item_id, item in content["items"].items():
        if item["status"] != "active":
            continue
        fragment = fragments.get(item_id)
        if not isinstance(fragment, dict) or any(not isinstance(fragment.get(side + "_html"), str) or
                not fragment[side + "_html"].strip() for side in ("front", "back")):
            raise ValueError(f"Fragment MathReact incomplet : {item_id}")
        for side in ("front_html", "back_html"):
            if re.search(r"<\s*(?:script|iframe|object|embed)\b|\bon[a-z]+\s*=|javascript\s*:", fragment[side], re.I):
                raise ValueError(f"Fragment actif non autorisé : {item_id}")
        for link in fragment.get("source_links", []):
            if not isinstance(link, dict) or not re.fullmatch(r"(?:cours|td[1-5])\.html(?:#[A-Za-z0-9_.:-]+)?", link.get("href", "")):
                raise ValueError(f"Source de fragment invalide : {item_id}")
    practice = load_practice(root, content)
    db = Database(data_dir or default_data_dir(), root, clock=clock, fault_hook=fault_hook)
    db.initialize(content)
    study = Study(db, content, practice, fragments, fuzzing=fuzzing)
    study.initialize()
    app = Flask(__name__, static_folder=None)
    app.config.update(TESTING=testing, MAX_CONTENT_LENGTH=16384, JSON_SORT_KEYS=False,
                      BACO_DB=db, BACO_CONTENT=content, BACO_ROOT=root, BACO_PORT=port,
                      BACO_TOKEN=secrets.token_urlsafe(32), BACO_FUZZING=fuzzing, BACO_STUDY=study)

    @app.before_request
    def protect():
        host = urlsplit("//" + request.host)
        if host.hostname not in ("127.0.0.1", "localhost", "::1") or host.username or host.password:
            raise ApiError("Adresse locale requise.", "invalid_host", 403)
        if request.path.startswith("/api/"):
            with db.connection() as connection:
                current = connection.execute("SELECT value_json FROM settings WHERE key='content_fingerprint'").fetchone()
            if current is None or json.loads(current[0]) != content["fingerprint"]:
                raise ApiError("Le contenu BACO a changé. Relancez cette version de l'application.", "content_updated", 409)
            if practice and request.path.startswith("/api/v1/study/"):
                with db.connection() as connection:
                    actual = connection.execute("SELECT value_json FROM adaptive_meta WHERE key='content_fingerprint'").fetchone()
                if actual is None or json.loads(actual[0]) != practice["fingerprint"]:
                    raise ApiError("Le parcours a changé. Relancez l'application.", "study_content_updated", 409)
        if request.method in ("POST", "PUT", "PATCH", "DELETE"):
            origin = request.headers.get("Origin")
            if origin != request.host_url.rstrip("/"):
                raise ApiError("Origine non autorisée.", "invalid_origin", 403)
            token = request.headers.get("X-BACO-Token", "")
            if not secrets.compare_digest(token, app.config["BACO_TOKEN"]):
                raise ApiError("La session a changé. Rechargez la page.", "invalid_token", 403)
            if request.mimetype != "application/json":
                raise ApiError("Un document JSON est requis.", "invalid_content_type", 415)

    @app.after_request
    def headers(response):
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["X-Frame-Options"] = "DENY"
        # Existing MathReact artifacts contain self-contained trusted scripts.
        response.headers["Content-Security-Policy"] = (
            "default-src 'self' data: blob:; script-src 'self' 'unsafe-inline'; "
            "style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; "
            "font-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; "
            "base-uri 'none'; form-action 'none'; object-src 'none'")
        return response

    @app.errorhandler(ApiError)
    def api_error(error):
        return jsonify(ok=False, error={"code": error.code, "message": error.message}), error.status

    @app.errorhandler(HTTPException)
    def http_error(error):
        messages = {404: "Page introuvable.", 405: "Action non autorisée.", 413: "Demande trop volumineuse.", 400: "Demande invalide."}
        return jsonify(ok=False, error={"code": "http_" + str(error.code),
                                      "message": messages.get(error.code, "La demande a échoué.")}), error.code

    @app.errorhandler(sqlite3.Error)
    @app.errorhandler(OSError)
    def storage_error(error):
        app.logger.error("BACO storage operation failed: %s", type(error).__name__)
        return jsonify(ok=False, error={"code": "storage_error", "message": "La sauvegarde a échoué. Réessayez sans changer l'évaluation."}), 503

    def payload(required, optional=()):
        data = request.get_json()
        if not isinstance(data, dict) or set(data) - set(required) - set(optional) or set(required) - set(data):
            raise ApiError("Champs de la demande invalides.")
        try:
            json.dumps(data, allow_nan=False)
        except (ValueError, TypeError):
            raise ApiError("Valeur JSON non finie ou invalide.")
        if "note" in data and (not isinstance(data["note"], str) or len(data["note"]) > 2000):
            raise ApiError("La note doit contenir au plus 2 000 caractères.")
        return data

    def queue_args():
        allowed = {"kind", "category", "td", "mode", "limit"}
        if set(request.args) - allowed:
            raise ApiError("Filtre inconnu.")
        kind = request.args.get("kind", "card")
        category = request.args.get("category", "all")
        mode = request.args.get("mode", "due")
        td = request.args.get("td") or None
        if kind not in ("card", "exercise") or category not in ("all", "recall", "understanding") or mode not in ("due", "practice"):
            raise ApiError("Filtre invalide.")
        if td and td not in {f"td{i}" for i in range(1, 6)}:
            raise ApiError("TD inconnu.")
        try:
            limit = int(request.args.get("limit", 50))
        except ValueError:
            raise ApiError("Limite invalide.")
        if not 1 <= limit <= 500:
            raise ApiError("Limite invalide.")
        return dict(kind=kind, category=category, td=td, mode=mode, limit=limit)

    @app.get("/api/v1/bootstrap")
    def bootstrap():
        cards = select_queue(db, content, kind="card", limit=1)
        exercises = select_queue(db, content, kind="exercise", limit=1)
        return jsonify(ok=True, app_version="2.1.0", content_version=content["version"],
                       timezone=db.policy()["timezone"], new_limit=db.policy()["new_limit"],
                       mutation_token=app.config["BACO_TOKEN"],
                       counts={"card_due": cards["counts"]["due"], "card_new": cards["counts"]["new"],
                               "exercise_due": exercises["counts"]["due"]},
                       next_due={"card": cards["next_due"], "exercise": exercises["next_due"]})

    @app.get("/api/v1/td/<td>/marks")
    def marks(td):
        if td not in {f"td{i}" for i in range(1, 6)}:
            raise ApiError("TD inconnu.", "unknown_td", 404)
        result = {}
        with db.connection() as connection:
            for row in connection.execute("SELECT id FROM catalog_items WHERE type='exercise' AND active=1"):
                item = db.item(connection, row[0])
                if item["td"] == td:
                    result[item["id"]] = db.public_state(db.state(connection, item), item)
        return jsonify(td=td, marks=result)

    @app.put("/api/v1/exercises/<item_id>/mark")
    def mark(item_id):
        return jsonify(db.mark(item_id, payload(("status", "expected_version", "mutation_id"))))

    @app.get("/api/v1/queue")
    def queue():
        return jsonify(select_queue(db, content, **queue_args()))

    @app.post("/api/v1/reviews")
    def review():
        data = payload(("item_id", "rating", "expected_version", "content_revision", "mutation_id"), ("note",))
        if not isinstance(data["item_id"], str) or not isinstance(data["content_revision"], str):
            raise ApiError("Question ou version invalide.")
        return jsonify(db.review(data, fuzzing=app.config["BACO_FUZZING"]))

    @app.get("/api/v1/items/<item_id>")
    def fragment(item_id):
        side = request.args.get("side", "front")
        if side not in ("front", "back") or set(request.args) - {"side"}:
            raise ApiError("Face invalide.")
        with db.connection() as connection:
            item = db.item(connection, item_id)
            state = db.state(connection, item)
        compiled = fragments.get(item_id)
        if not compiled or not isinstance(compiled.get(side + "_html"), str):
            raise ApiError("Le contenu compilé de cette question est indisponible.", "missing_fragment", 503)
        result = {"id": item_id, "type": item["type"], "version": state["version"],
                  "content_revision": item["revision"], "html": compiled[side + "_html"],
                  "category": item.get("category"), "chapter": item.get("chapter"),
                  "is_new": not state["version"], "due": state["due"]}
        if item["type"] == "exercise":
            result.update(td=item["td"], exercise=item.get("exercise", ""), label=item.get("label", ""))
        if side == "back":
            result.update(source_links=compiled.get("source_links", []),
                          grading_criteria=item.get("grading_criteria", []),
                          suggestions=suggestions(db, content, item_id))
        return jsonify(result)

    @app.get("/api/v1/items/<item_id>/suggestions")
    def related(item_id):
        return jsonify(id=item_id, suggestions=suggestions(db, content, item_id))

    @app.get("/api/v1/items/<item_id>/history")
    def history(item_id):
        with db.connection() as connection:
            db.item(connection, item_id, active=False)
            result = {"id": item_id}
            for key, table, order in (("marks", "mark_events", "event_id"), ("attempts", "review_attempts", "attempt_id")):
                result[key] = [{"happened_at": row["happened_at"], **json.loads(row["data_json"])} for row in connection.execute(
                    f"SELECT happened_at,data_json FROM {table} WHERE item_id=? ORDER BY {order} DESC LIMIT 100", (item_id,))]
        return jsonify(result)

    @app.get("/api/v1/study/overview")
    def study_overview():
        return jsonify(study.overview())

    @app.get("/api/v1/study/analytics")
    def study_analytics():
        return jsonify(study.analytics())

    @app.post("/api/v1/study/sessions")
    def study_start():
        return jsonify(study.start(payload(("mode", "mutation_id"), ("module_id",))))

    @app.get("/api/v1/study/sessions/<session_id>")
    def study_session(session_id):
        return jsonify(study.session(session_id))

    @app.post("/api/v1/study/sessions/<session_id>/<action>")
    def study_action(session_id, action):
        required = ("expected_version", "mutation_id")
        optional = ()
        if action == "answer":
            required += ("rating",)
            optional = ("note", "feedback_code")
        elif action == "check":
            required += ("answer",)
        elif action not in ("reveal", "hint", "close", "resync"):
            raise ApiError("Action inconnue.", "unknown_action", 404)
        data = payload(required, optional)
        if "feedback_code" in data and (not isinstance(data["feedback_code"], str) or len(data["feedback_code"]) > 100):
            raise ApiError("Code de difficulté invalide.")
        return jsonify(study.act(session_id, action, data))

    @app.post("/api/v1/study/feedback")
    def study_feedback():
        return jsonify(study.feedback(payload(("item_id", "kind", "mutation_id"), ("note",))))

    @app.get("/api/v1/study/hints/<item_id>")
    def study_hints(item_id):
        study.available()
        if set(request.args) - {"level"}:
            raise ApiError("Filtre inconnu.")
        try:
            level = int(request.args.get("level", "1"))
        except ValueError:
            raise ApiError("Niveau d'indice invalide.")
        hints = study.practice["hints"].get(item_id, [])
        if not 1 <= level <= len(hints):
            raise ApiError("Indice introuvable.", "unknown_hint", 404)
        return jsonify(ok=True, id=item_id, level=level, html=hints[level-1], total=len(hints))

    @app.get("/")
    def home():
        return serve_path("index.html")

    @app.get("/<path:path>")
    def serve_path(path):
        relative = Path(path)
        if ".." in relative.parts or relative.is_absolute() or any(part.startswith(".") for part in relative.parts):
            raise ApiError("Page introuvable.", "not_found", 404)
        is_page = path in PAGES
        is_asset = path.startswith("assets/") and relative.suffix.lower() in ASSET_SUFFIXES
        if not (is_page or is_asset):
            raise ApiError("Page introuvable.", "not_found", 404)
        selected = root / relative
        if selected.is_symlink() or any(p.is_symlink() for p in selected.parents if p != root.parent):
            raise ApiError("Page introuvable.", "not_found", 404)
        resolved = selected.resolve()
        if not resolved.is_relative_to(root) or not resolved.is_file():
            raise ApiError("Page introuvable.", "not_found", 404)
        return send_file(resolved)

    return app
