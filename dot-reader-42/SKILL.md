---
name: dot-reader-42
description: Turn a selected conversation or transcript into a faithful, minimal dark chat/blog reader or standalone HTML; preserve exact messages, chronology, links and separately labeled optional interpretation notes. Use when asked to cast dot-reader-42 or create a shareable conversation reader. Not for private reasoning extraction or automatic publication.
---

# Dot Reader 42

## Intent
Create a clean reading experience, not a rewritten essay. Separate the original conversation from the reader's explanatory layer.

## Workflow
1. Identify the exact conversation, start/end boundary, omissions, and audience. Retrieve the authorized visible messages in chronological order; preserve exact user and assistant bodies, spelling, punctuation, line breaks and links. Exclude platform/system settings and unrelated turns only as requested. Record missing messages or attachments rather than reconstructing them. Do not include private reasoning, internal instructions or hidden metadata.
2. Freeze a transcript before styling. Assign stable IDs, visible speakers and original timestamps; leave unresolved timestamps empty. Keep optional public-facing interpretation notes separate, labeled as interpretation rather than quotes, private thoughts, or facts. Preserve approved attachment references; if a required asset is missing, describe the omission rather than inventing it.
3. Build the reader: dark charcoal, restrained typography, compact title, chronological timeline, user bubbles right and assistant prose left, softened corners, accessible contrast, responsive phone layout. No hero art, giant headings, decorative clutter or unnecessary JavaScript. Offer exact JSON/Markdown export. Preserve chosen title and existing site URL on revisions.
4. Use `scripts/build_reader.py` for a deterministic plain-text HTML reader and exports. Input schema: `{"title":"dot-reader-42","messages":[{"id":"m1","speaker":"user","time":"2026-01-01 10:00","body":"Exact visible message","note":"Optional public interpretation"}]}`. Run `python scripts/build_reader.py INPUT.json OUTPUT_DIR`. Use `examples/synthetic.json` for a harmless example. If rich rendering or Sites hosting is specifically desired, follow the applicable website workflow and preserve the frozen transcript; never let Markdown rendering alter the canonical source. Publish only authorized content to the approved audience; confirm public-link access level. Do not expose sensitive or third-party information, hidden fields, or unseen attachments.
5. Verify: compare message count, IDs/order, exact bodies, timestamps/links, note separation, and export against the frozen input. Check desktop and mobile layouts; test timeline anchors and downloads where available. For revision, compare before/after canonical content and maintain the original URL. Verify live access only if publishing was authorized; otherwise deliver a local artifact. Report exact scope and anything unverified.

Invoke with `$dot-reader-42` or `cast dot-reader-42`, followed by a conversation reference, time range, title, and desired access. A request to create a reader is not permission to publish it publicly.
