# Past-question content pipeline and private pilot

This folder holds tooling only. **Academic content never lives in git.** Source documents (`/the-pdf/`, `/Recalro-EKSU-Materials/`) and everything extracted from them (`/private-content/`) are gitignored.

## Run the private pilot (local only)

```bash
python3 -I tools/content-pipeline/export_app_data.py   # approved + verified questions → private-content/eksu/app-data/
npm run pilot                                          # http://127.0.0.1:8100/
```

`tools/pilot-server.js` wraps the unchanged `server.js` handler and:
- binds to **127.0.0.1 only**, so nothing is reachable from the network
- serves `GET /__pilot/pastq/*.json` from `private-content/eksu/app-data/`
- returns 403 for `/the-pdf`, `/private-content`, `/Recalro-EKSU-Materials` and `/tools`

Papers approved with `scope: "public"` in `approvals.json` are also exported to `data/pastq/` (committed and deployed). The live site loads only those. On `localhost` the app tries the private pilot first, then `data/pastq/`. Unapproved papers and held-back questions are never exported.

**Published 2026-12-02 at the product owner's request, before publication clearance:** GST 118 2011/12 and GST 116 2016/17 (92 verified questions).

> `npm run dev` (plain `server.js`) serves the whole project folder on all network interfaces, including the private folders. Use `npm run pilot` while those folders exist on disk. Hardening `server.js` is a backend change and is listed for review.

## Pipeline stages

| Step | Tool | Output (gitignored) |
|---|---|---|
| Scan, hash, text layer | `scan.py` | `scan.json`, per-file text |
| Render scanned pages | `render.py` | PNG pages |
| OCR (macOS Vision) | `ocr.swift` (compile with `swiftc -O ocr.swift -o ocr`) | per-page text |
| Duplicate pages | `textdup.py` | report |
| Inventory | `build_inventory.py` | `INVENTORY.md`, `inventory.json` |
| Transcription + verification | `private-content/eksu/build_*.py` (private, hand-checked against page images) | `questions/<paper>.json` (every question, every status) |
| Approval gate + export | `export_app_data.py` + `private-content/eksu/approvals.json` | `app-data/index.json`, `app-data/<paper>.json` |

Export rules: only papers listed in `approvals.json`, and within them only questions with `status: "verified"`, are exported. The app also refuses any question without an integer answer and `source.verified`.

## Content labels
Every question carries `source.kind`, rendered by the app as:
- `past`: Historical EKSU exam question
- `compiled`: Compiled practice (not an EKSU paper), e.g. third-party booklets, if ever cleared
- `generated`: Recalro practice question

Explanations are always labelled as written by Recalro, not EKSU.
