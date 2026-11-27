# BACO V2 backend integration contract

All API routes use JSON and same origin. No route writes learning history except explicit mark and review requests. Bootstrap returns `mutation_token`; writes send `X-BACO-Token` and browser `Origin`. Responses use `Cache-Control: no-store`.

## Endpoints

- `GET /api/v1/bootstrap`: `{ok:true, app_version:'2.0.0', content_version, timezone, new_limit, mutation_token, counts:{card_due,card_new,exercise_due}, next_due:{card,exercise}}`.
- `GET /api/v1/td/td1/marks`: `{td:'td1',marks:{'<id>':{id,status,version,due,content_revision}}}`. Missing state is `none`, version 0.
- `PUT /api/v1/exercises/<id>/mark`: `{status:'none'|'green'|'orange'|'red',expected_version:0,mutation_id:'UUID'}`. Response `{ok:true,id,status,version,due,qualifying_count,content_revision}`. Same state is a no-op. Exact UUID replay returns the original committed response.
- `GET /api/v1/queue?kind=card|exercise&category=all|recall|understanding&td=td1&mode=due|practice&limit=50`: `{kind,items:[{id,type,category,td,exercise,label,chapter,version,content_revision,due,status,is_new}],counts:{due,new,total,new_remaining_today},next_due}`. Default mode due. Practice exercise includes only marked items. Practice card permits existing and new cards but daily new limit still enforced on first rating. No answer-bearing titles or prerequisites in queue metadata for cards.
- `GET /api/v1/items/<id>?side=front|back`: `{id,type,version,content_revision,html,category,chapter,is_new,due}`. Exercise metadata also includes `td`, `exercise`, and `label`. Back adds `source_links:[{href,label}]`, `grading_criteria` and optional `suggestions`. Front returns only front HTML and generic metadata, not the back. Fetch/reveal does not mutate data.
- `POST /api/v1/reviews`: `{item_id,rating,expected_version,content_revision,mutation_id,note?}`. Cards use integer ratings 1,2,3,4. Exercises use red/orange/green. Response `{ok:true,id,type,status?,version,due,qualifying_count,content_revision,qualification_reason,suggestions?}`.
- `GET /api/v1/items/<id>/history`: `{id,marks:[...],attempts:[...]}`. Notes are JSON text, never HTML.

Errors: JSON `{ok:false,error:{code,message}}` with 400 invalid input, 403 token/origin, 404 unknown item, 409 stale version/revision or UUID reuse, 413 oversized payload, 429 daily new limit and 503 storage failure. A running process with an outdated content fingerprint returns 409 `content_updated` until restarted. On conflict refresh state; on connection loss retry the identical UUID and payload. The UI must serialize clicks per item and never declare a successful save before acknowledgement.

## Content/build boundary

`content/learning/cards.json` has `cards` array; `questions.json` has `questions` array. Every item has `id`, string `revision`, `status`, integer `complexity`, `complexity_rationale`, `prerequisites`, `competencies`, `knowledge_ids`, `chapter`, `order`. Cards have `category`; exercises have `td`, `exercise`, `label`. Extra authoring fields are preserved. `catalog.json` contains `content_version`, `knowledge`, `competencies`, `edges`, `callout_map`. `assets/learning/fragments.json` is a build-generated object mapping ID to `{front_html,back_html,source_links:[{href,label}]}`. Every active item must have both nonempty compiled sides before database initialization. Unsafe HTML, missing fragments or unsafe source links abort startup before creating the personal data directory. The file is loaded by the server, never served as a raw asset. Only approved compiled pages and assets with safe extensions are served; authoring JSON and private state are not web-accessible.

App factory: `create_app(project_root=None, data_dir=None, clock=None, testing=False, port=8765, fuzzing=True)`. Pass temporary `data_dir` and UTC aware callable `clock` in tests. CLI `python -m server.cli serve --port 8765 --no-browser`, `backup`, `verify`, `export --output PATH`, `restore --from PATH --output NEW_DB`, `settings --new-limit N`.

## Ordering, storage, and offline startup

Due cards retain ascending exact due timestamp. Only equal-timestamp ties are interleaved across knowledge/competencies. Due exercises retain due-date, color and complexity priority, interleaving TDs only within exact priority ties. The last actual review influences the first tie choice. New understanding cards become eligible for admission after a related knowledge card has been introduced, with an unrelated gap where available; this does not lock unknown prerequisites or infer mastery. Suggestions contain at most two course links, plus available recall, understanding and related exercise links.

Use `./setup-baco.sh` for a clean offline, hash-checked virtual environment, then `./start-baco.sh --no-browser` if browser launch is unwanted. Python 3.11 or newer is required. Default data lives outside the project in the XDG data directory. Set `BACO_DATA_DIR=/absolute/path` for an isolated test database, or pass `--data-dir` before the CLI subcommand. The CLI `settings` command can update the daily new limit and apply an explicitly supplied policy JSON without rescheduling existing state. Backups use SQLite backup, exports contain JSON, and restore requires a new destination.
