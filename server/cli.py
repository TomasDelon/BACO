"""Local launcher and explicit data maintenance commands."""
from __future__ import annotations

import argparse
from copy import deepcopy
import json
import os
from pathlib import Path
import sys
import threading
from urllib.request import urlopen
import webbrowser

from werkzeug.serving import make_server

from .app import create_app
from .db import Database, default_data_dir, restore_to_new


def main(argv=None):
    parser = argparse.ArgumentParser(description="BACO : application locale de révision")
    parser.add_argument("--data-dir", type=Path, default=Path(os.environ.get("BACO_DATA_DIR", default_data_dir())))
    sub = parser.add_subparsers(dest="command", required=True)
    serve = sub.add_parser("serve")
    serve.add_argument("--port", type=int, default=int(os.environ.get("BACO_PORT", "8765")))
    serve.add_argument("--no-browser", action="store_true")
    sub.add_parser("verify")
    backup = sub.add_parser("backup")
    backup.add_argument("--output", type=Path)
    export = sub.add_parser("export")
    export.add_argument("--output", type=Path, required=True)
    restore = sub.add_parser("restore")
    restore.add_argument("--from", dest="source", type=Path, required=True)
    restore.add_argument("--output", type=Path, required=True)
    settings = sub.add_parser("settings")
    settings.add_argument("--new-limit", type=int)
    settings.add_argument("--policy-file", type=Path)
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    data_dir = args.data_dir.expanduser().resolve()
    if data_dir.is_relative_to(root):
        parser.error("Les données personnelles doivent rester hors du dossier remplaçable BACO.")
    os.umask(0o077)
    try:
        if args.command == "restore":
            print(restore_to_new(args.source, args.output))
            return 0
        if args.command == "serve":
            if not 1024 <= args.port <= 65535:
                parser.error("Le port doit être compris entre 1024 et 65535.")
            app = create_app(project_root=root, data_dir=data_dir, port=args.port)
            # Loopback is hard-coded; no host flag, debug mode, reloader or service.
            server = make_server("127.0.0.1", args.port, app, threaded=False)
            address = f"http://127.0.0.1:{args.port}/"
            if not args.no_browser:
                def open_when_ready():
                    try:
                        with urlopen(address + "api/v1/bootstrap", timeout=5) as response:
                            if response.status == 200:
                                webbrowser.open(address)
                    except OSError:
                        pass
                opener = threading.Timer(.15, open_when_ready)
                opener.daemon = True
                opener.start()
            print(f"BACO est prêt : {address}\nDonnées : {data_dir / 'study.sqlite3'}\nCtrl+C pour arrêter.", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
            finally:
                server.server_close()
            return 0
        db = Database(data_dir, root)
        if not db.path.is_file():
            parser.error("Aucune base BACO. Lancez d'abord l'application.")
        if args.command == "verify":
            result = db.integrity()
            print(json.dumps(result, indent=2))
            return 0 if result["integrity_check"] == "ok" and not result["foreign_key_errors"] else 1
        if args.command == "backup":
            print(db.backup(args.output))
        elif args.command == "export":
            if args.output.exists():
                raise ValueError("Le fichier de destination existe déjà.")
            args.output.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
            with args.output.open("x", encoding="utf-8") as handle:
                json.dump(db.export(), handle, ensure_ascii=False, indent=2)
            args.output.chmod(0o600)
            print(args.output)
        elif args.command == "settings":
            policy = deepcopy(db.policy())
            if args.policy_file:
                policy = json.loads(args.policy_file.read_text())
            if args.new_limit is not None:
                policy["new_limit"] = args.new_limit
            if policy != db.policy():
                db.set_policy(policy)
            print(json.dumps(policy, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError) as error:
        print(f"BACO : {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
