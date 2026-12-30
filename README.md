# dot-reader-42

A small, reusable Codex skill for turning a conversation into a shareable reading artifact without rewriting it. The intent is to make an intellectual exchange readable outside the chat application while retaining the exact source and keeping commentary distinct.

## Invoke

Copy `dot-reader-42/` into your Codex skills directory (`~/.codex/skills/`), then invoke `$dot-reader-42` or `cast dot-reader-42` with the source conversation, boundary, and desired access. For example:

> Cast dot-reader-42 on this conversation from the first substantive message onward. Preserve exact messages and timestamps, use a minimal dark chat/blog layout, and return a local reader. Do not publish yet.

The skill works with authorized visible conversation content. Public publishing is a separate, explicit action; the repository contains no real conversation data.

## What the workflow does

| Stage | Method and purpose |
|---|---|
| Collect | Resolve the conversation and exact time range. Include visible user and assistant turns in chronological order, excluding settings/unrelated turns only as specified. Flag missing source data. |
| Freeze | Preserve literal body text, line breaks, speaker, stable IDs, timestamps and approved links. Separate public interpretation notes from source text; exclude hidden instructions and private reasoning. |
| Render | Minimal charcoal chat/blog reader: compact heading, right-aligned user bubbles, left-aligned assistant prose, soft corners, chronological timeline, responsive layout. No decorative hero or external dependencies. |
| Export | Canonical JSON, Markdown transcript, and HTML; notes remain distinct. |
| Verify | Compare exact source order, text and export, test anchors and desktop/mobile layout, and check publication access if authorized. For revisions, preserve the existing site address and compare original content before/after. |

This is the abstraction of an actual workflow: a curated conversation was published as a reader, then the visual treatment was simplified in place without changing its 23 selected messages or timeline, and optional annotations were retained separately. The source transcript, private context, original site's URL, and account data are intentionally absent here. The portable renderer is a fresh implementation of the reusable method, not the private site's source code.

## Try it locally

Python 3.10+; standard library only. Use the synthetic example:

```sh
python dot-reader-42/scripts/build_reader.py dot-reader-42/examples/synthetic.json demo-output
python -m http.server 8000 --bind 127.0.0.1 --directory demo-output
```

Open `http://127.0.0.1:8000/reader.html`. Stop the temporary server with Ctrl+C. Files: `reader.html`, `transcript.json`, `transcript.md`. The JSON is the authoritative fidelity export. The HTML displays the literal Markdown/source text safely instead of executing markup or fetching external assets; richer rendering and hosting can be selected in the skill workflow.

## Boundaries

No private reasoning, internal settings, hidden metadata, or unauthorized third-party data. An annotation explains the visible exchange; it never masquerades as the original text or a hidden chain of thought. A missing message is a missing message, never an invitation to reconstruct it. The skill does not publish anything automatically.

## Verification

Skill validation passed. The synthetic renderer was exercised in real headless Chrome at 1440x900 and 390x844: exact text and order, note separation, inert embedded markup, no horizontal overflow, timeline navigation, and an exact downloaded JSON transcript all passed when served on loopback HTTP. Browser download via the file:// URL did not complete; use the documented local HTTP command. Mobile is emulated, not a physical phone. No actual private transcript or live site was used in these tests.
