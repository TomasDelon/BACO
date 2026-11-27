"""Pure queue selection and optional prerequisite suggestions, never review credit."""
from datetime import datetime
import json
from itertools import groupby

from . import scheduling


def item_summary(item, state, *, new=False):
    result = {"id": item["id"], "type": item["type"], "version": state["version"],
              "content_revision": item["revision"], "due": state["due"], "is_new": new,
              "category": item.get("category"), "chapter": item.get("chapter")}
    if item["type"] == "exercise":
        result.update(td=item["td"], exercise=item.get("exercise", ""), label=item.get("label", ""), status=state["status"])
    return result


def relation(item, kind):
    if kind == "exercise":
        return {item.get("td")}
    return set(item.get("knowledge_ids", []) or item.get("competencies", []))


def interleave_ties(entries, priority, kind, previous):
    """Only rotate equally due/prioritized items; oldest due never moves back."""
    result = []
    previous_relation = relation(previous, kind) if previous else set()
    for _, equal_entries in groupby(entries, key=priority):
        remaining = sorted(equal_entries, key=lambda pair: pair[0]["id"])
        while remaining:
            choice = next((i for i, pair in enumerate(remaining)
                           if not relation(pair[0], kind) & previous_relation), 0)
            selected = remaining.pop(choice)
            result.append(selected)
            previous_relation = relation(selected[0], kind)
    return result


def admit_new(entries, limit, introduced_knowledge, previous):
    """Preserve course order, inserting supported understanding after a gap.

    Prerequisites guide ordering, never create an artificial study lock. A card
    whose knowledge is not yet introduced remains in the ordinary source order.
    """
    remaining = list(entries)
    admitted = []
    known = set(introduced_knowledge)
    last = previous
    while remaining and len(admitted) < limit:
        choice = 0
        if last and last.get("category") == "recall":
            for index, (item, state) in enumerate(remaining):
                knowledge = set(item.get("knowledge_ids", []))
                if item.get("category") == "understanding" and knowledge and knowledge <= known and not relation(item, "card") & relation(last, "card"):
                    choice = index
                    break
        selected = remaining.pop(choice)
        admitted.append(selected)
        known.update(selected[0].get("knowledge_ids", []))
        last = selected[0]
    return admitted


def select_queue(db, content, *, kind, category="all", td=None, mode="due", limit=50):
    now = db.now()
    with db.connection() as connection:
        policy = db.policy(connection)
        today = scheduling.local_day(now, policy["timezone"]).isoformat()
        available_new = max(0, policy["new_limit"] - db.new_count_today(connection, now, policy))
        previous_row = connection.execute("SELECT c.metadata_json FROM review_attempts r JOIN catalog_items c ON c.id=r.item_id WHERE r.item_type=? ORDER BY r.attempt_id DESC LIMIT 1", (kind,)).fetchone()
        previous = json.loads(previous_row[0]) if previous_row else None
        rows = connection.execute("SELECT id FROM catalog_items WHERE active=1 AND type=?", (kind,)).fetchall()
        due, new, future = [], [], []
        for row in rows:
            item = db.item(connection, row["id"])
            if category != "all" and item.get("category") != category:
                continue
            if td and item.get("td") != td and td not in item.get("tds", []):
                continue
            state = db.state(connection, item)
            entry = (item, state)
            if kind == "card":
                if not state["version"]:
                    new.append(entry)
                elif item["needs_refresh"] or datetime.fromisoformat(state["due"]) <= now:
                    due.append(entry)
                else:
                    future.append(entry)
            elif state["status"] != "none":
                if item["needs_refresh"] or state["due"] <= today:
                    due.append(entry)
                else:
                    future.append(entry)
        if kind == "card":
            priority = lambda pair: min(pair[1]["due"], scheduling.iso(now)) if pair[0]["needs_refresh"] else pair[1]["due"]
            due.sort(key=lambda pair: (priority(pair), pair[0]["id"]))
            due = interleave_ties(due, priority, kind, previous)
            future.sort(key=lambda pair: (pair[1]["due"], pair[0]["id"]))
            introduced_knowledge = set()
            for row in connection.execute("SELECT c.metadata_json FROM catalog_items c JOIN card_state s ON c.id=s.item_id"):
                introduced_knowledge.update(json.loads(row[0]).get("knowledge_ids", []))
            # Source/prerequisite order is reviewed in the catalog. Within an
            # equal order tier, introduce a short understanding question as soon
            # as related recall has been introduced, without an artificial lock.
            new.sort(key=lambda pair: (pair[0].get("order", 0), pair[0].get("chapter", 0), pair[0]["id"]))
            admitted = admit_new(new, available_new, introduced_knowledge, due[-1][0] if due else previous)
        else:
            color = {"red": 0, "orange": 1, "green": 2}
            priority = lambda pair: (min(pair[1]["due"], today) if pair[0]["needs_refresh"] else pair[1]["due"],
                                     color[pair[1]["status"]], -pair[0]["complexity"])
            due.sort(key=lambda pair: (*priority(pair), pair[0]["id"]))
            due = interleave_ties(due, priority, kind, previous)
            future.sort(key=lambda pair: (*priority(pair), pair[0]["id"]))
            admitted = []
        chosen = due + (future if mode == "practice" else []) + admitted
        summaries = [item_summary(item, state, new=not state["version"]) for item, state in chosen[:limit]]
        return {"kind": kind, "mode": mode, "items": summaries,
                "counts": {"due": len(due), "new": len(admitted), "total": len(chosen),
                           "new_remaining_today": available_new},
                "next_due": min((state["due"] for _, state in future), default=None)}


def suggestions(db, content, item_id):
    with db.connection() as connection:
        item = db.item(connection, item_id)
        if item["type"] != "exercise":
            return []
        state = db.state(connection, item)
        recent = [row[0] for row in connection.execute(
            "SELECT rating FROM review_attempts WHERE item_id=? ORDER BY attempt_id DESC LIMIT 2", (item_id,))]
        if not (state["status"] == "red" or len(recent) == 2 and all(x != "green" for x in recent)):
            return []
        direct = set(item.get("prerequisites", []))
        results = []
        nodes = {x["id"]: x for x in content["catalog"].get("knowledge", [])}
        for key in sorted(direct):
            node = nodes.get(key, {})
            refs = node.get("source_refs", node.get("sources", []))
            for ref in refs[:1]:
                if isinstance(ref, dict):
                    href = ref.get("href")
                    if not href and isinstance(ref.get("page"), str) and ref.get("anchor"):
                        href = ref["page"].removesuffix(".html") + ".html#" + ref["anchor"]
                    if not href and ref.get("path") in {"content/cours.json", *{f"content/td{i}.json" for i in range(1, 6)}}:
                        anchor = ref.get("block_id", ref.get("anchor"))
                        if anchor:
                            href = ref["path"].split("/")[-1].replace(".json", ".html") + "#" + anchor
                    if href:
                        if sum(x["type"] == "course" for x in results) < 2:
                            results.append({"type": "course", "href": href, "label": node.get("label", "Rappel du cours")})
        active = [db.item(connection, r[0]) for r in connection.execute("SELECT id FROM catalog_items WHERE active=1")]
        related_cards = [x for x in active if x["type"] == "card" and direct & set(x.get("knowledge_ids", []))]
        related_cards.sort(key=lambda x: (x.get("order", 0), x["id"]))
        selected_cards = []
        for category in ("recall", "understanding"):
            candidate = next((x for x in related_cards if x["category"] == category), None)
            if candidate:
                selected_cards.append(candidate)
        for related in selected_cards:
            results.append({"type": "card", "id": related["id"], "href": "flashcards.html?item=" + related["id"],
                            "label": "Revoir un prérequis" if related["category"] == "recall" else "Comprendre ce prérequis"})
        related_exercises = [x for x in active if x["type"] == "exercise" and x["id"] != item_id and
                             set(x.get("competencies", [])) & set(item.get("competencies", []))]
        related_exercises.sort(key=lambda x: (x["complexity"], x["id"]))
        if related_exercises:
            x = related_exercises[0]
            results.append({"type": "exercise", "id": x["id"], "href": x["td"] + ".html#" + x.get("exercise", ""),
                            "label": "Exercice lié : " + x.get("label", x["td"].upper())})
        return results[:5]
