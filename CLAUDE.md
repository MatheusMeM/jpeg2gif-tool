# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Flask web app that turns a batch of uploaded JPEGs into a single animated GIF. The whole app is one file (`JPEG2GIF.py`) plus two Jinja templates (`index.html`, `reorder.html`).

## Versioned folders — read this first

This is **not** a package with a history; it's four self-contained copies side by side:

```
JPEG2GIF tool v0.1/  imageio.mimsave, duration in seconds
JPEG2GIF tool v0.2/  (≈ v0.1)
JPEG2GIF tool v0.3/  + allowed_file() validation, + static assets (SF fonts, bg image, startup sound)
JPEG2GIF tool v0.4/  ← current. PIL Image.save for the GIF, duration in ms, README + requirements
```

**Work in `JPEG2GIF tool v0.4/` unless told otherwise.** To make a new version, copy the whole latest folder to the next `vN` and edit there — do not refactor across folders.

## Run / develop (do everything from inside a version folder)

```bash
cd "JPEG2GIF tool v0.4"
pip install -r requirements.txt        # Flask 2.1.2, Pillow 9.2.0, imageio 2.20.0
C:/Python313/python.exe JPEG2GIF.py    # dev server, debug=True, http://127.0.0.1:5000
```

No build step, no linter, no tests. `imageio` is still in requirements/imports of v0.4 but unused — PIL does the GIF work now.

## Request flow

1. `GET /` → `index.html`. Any file-input change or drop **auto-submits** the form (no upload button).
2. `POST /upload` → saves every file to `static/uploads/<original filename>`, renders `reorder.html`.
3. `reorder.html`: SortableJS drag-reorders the `<li>` list. On drop, `onEnd` **rebuilds `#gif-form` from scratch** by cloning the (now reordered) hidden `filenames` inputs and re-appending the delay/loop fields + button. That clone-on-reorder is the only thing that captures order — the form's original hidden inputs are wiped each drop.
4. `POST /create_gif` → opens the files in submitted order, writes `gifs/output.gif`, returns it as a download.

## Gotchas that bite

- **Duration units differ by version.** v0.4 passes `duration=delay` (ms) straight to PIL; older versions did `duration=delay/1000` for imageio (seconds). This is the whole point of the v0.4 "fixed timing" changelog — don't reintroduce the `/1000`.
- **`gifs/output.gif` is a single fixed path**, overwritten every run. No per-session isolation, so concurrent users clobber each other.
- **Uploads are never cleaned up** and are saved under the raw client filename (no `secure_filename`, no dedup). `static/uploads/` accumulates and can collide.
- `app.secret_key` is hardcoded (`'supersecretkey'`) — only used for `flash`; fine for local dev, not for exposure.
- SortableJS is loaded from a CDN in `reorder.html` — reordering silently breaks offline.
