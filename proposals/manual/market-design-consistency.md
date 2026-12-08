---
kind: proposal
status: proposal (nothing below is implemented yet)
scope: all market-channel videos
---

# Market design consistency — proposal

**Status:** everything here is a **proposal**. Today's effective rules are the manual, `DESIGN.md`, and the market template as they stand. The engine (`motionboard` `brush`) and the checks (`guards`, `overlapqa`) are **not** changed by this document. Applying it needs the manual lock and user approval.

## Why

Review of the market design and template found that the same look keeps being produced by engine defaults and by one sentence in `DESIGN.md`, not by a rule written for the channel. Fixes must therefore be stated as channel-wide rules and placed where they are enforced, not tied to any single video.

## Rules for every market video

1. **Comparison lines (graph/trend/period lines):** thin, smooth, **non-red** by default, with no graph-line exception. A legacy, explicitly styled red brush stays available only for non-graph warning accents and for compatibility with old projects; it is not recommended for any new graph line.
2. **Palette:** the existing dark-neutral stage palette is kept. Red stays an accent for blockage/risk, circles and bans — **outside the graph line itself**. No new colors, no skin change.
3. **Caption-safe separation:** graphics, labels and cards stay above the subtitle zone; where a name caption is shown, graphics end above it. Text and caption areas must not overlap graphics or each other. Intentional geometric contact (e.g. an axis meeting a line, a connector touching a node, a circle around a figure) is a design choice and is not text/caption overlap.
4. **Speech order:** items appear in the order the narration says them, one at a time. Earlier items dim or the scene is split; many graphics are not placed at once without a stated reason.

## Assigned changes (all proposed)

| Where | Change | Needs |
|---|---|---|
| `manual/README.md` §3 | One line: market graphics follow rules 1–4 above, details in design/template. No values here. | manual lock |
| `DESIGN.md` §3-1 usage | Change the "time/period = `brush` bar" advice to: default thin neutral smooth line for graph lines; the legacy red brush is for non-graph warning accents and old-project compatibility only, not recommended for new graph lines. | manual lock |
| `DESIGN.md` §2 | Add a **safe area** line (subtitle zone, name-caption zone). Take the values from the engine's existing constants; verify by measurement before writing numbers. | manual lock |
| `manual/templates/market-analysis.md` §6 | Replace the repeated "fixed values" line with a pointer to `DESIGN.md` §2; add the speech-order line (one new graphic per beat). | manual lock |
| `skills/video-pitfalls` | One line each: red-brush graph default; items placed all at once; graphic/caption overlap — each with its blocking place. Write each as a sanitized design decision (what to do and why); do not copy the user's verbatim words into the public repo. | manual lock |

One rule lives in one place: principle in the manual, structure in the template, values in `DESIGN.md` and engine constants, enforcement in checks.

## Renderer and test follow-up (proposed, not done)

- **Renderer:** give `brush` selectable color/texture; default to a thin neutral smooth line; keep the red textured brush only as an explicitly styled legacy option for non-graph warning accents and old projects, not recommended for new graph lines. Use existing palette tokens only. Re-rendering older videos changes their look unless they set the old style explicitly.
- **`guards`:** a warning-level check that flags many graphic elements appearing together in one beat, with an opt-out that requires a reason. The message asks "were they split in speech order?" rather than enforcing a number.
- **`overlapqa`:** add graphic–caption and graphic–text overlap (today only text-related overlap is measured); exclude intentional geometric contact from the count; start as report-only.
- **Tests / verification:** a one-scene test project covering default line, explicit legacy red brush (non-graph accent) and tiles; render frames and compare palette, fonts, caption box against an approved reference scene; run `preflight` and `guards` and confirm the new warnings fire and clear as intended.

## Stage roles (reference only)

Model roles are fixed in the source config: Sonnet for production, Opus for decisions, Fable for review. Style and design documents should **not** repeat them; they only point to that config.

## Not proposed

Removing red, replacing the palette, new skins, new transition effects, or promoting any single video to a model for all.
