# Evidence-first evaluation / 証跡中心の評価

This repository provides candidate routes, not a connected pipeline. Select one
small use case, review the exact upstream commit and dependencies, obtain
permission, then run in an isolated workspace. Do not treat any example or
benchmark reported by an upstream author as our own measurement.

| Route | Synthetic test input | Evidence required | Not claimed |
|---|---|---|---|
| Character | Fictional head or consented test material; start with a fictional fixture for planning | Front/side silhouette, expression comparison, editability, privacy review; device FPS and memory | Face identity or medical accuracy |
| Inert object | Original stylized toy desk lamp, no real technical blueprints | Part boundaries, front/side/back contour, reviewed still, stable interaction | Engineering CAD accuracy |
| Illustration | Original benign mechanical dial or educational concept | Label correctness, keyboard access, reduced-motion screenshot | General-purpose 3D reconstruction |
| Presentation | Original GLB of a simple primitive | Stage stills, frame count, alpha against dark/light backgrounds, loop continuity | Sketch-to-mesh conversion |
| Environment | Synthetic empty room with known 2 m wall; no actual home footage | Reference-camera comparison, scale error, measured/estimated/guessed labels, frame-time and memory; reopen in clean project | Survey-grade dimensions, fully reconstructed unseen geometry |
| Icon | Original abstract UI glyph; only after approved cloud budget | Still review, alpha edges, loop and artifact format | Editable 3D mesh |

Record exact versions, OS/GPU, rendered previews, runtime and failure logs.
Compare visual and quantitative quality in the same camera and scale; do not
substitute one for the other. For exported meshes, record vertex/triangle counts,
units, axis, textures and scene reopening. Record missing surfaces as unknown.
If a route cannot exchange a documented file format with the next tool, retain
it as a separate tool. Do not add automatic retry loops or background services.

## Quality decision

Set thresholds **before testing** and adapt them to the task. For a synthetic
room, example targets could be scale error <= 5%, no camera drift past a marked
point, and all unknown surfaces explicitly labeled. For an interactive demo,
choose a frame-time/memory budget appropriate to the real device; confirm
keyboard usability and fallback. Example thresholds are not measurements.

Treat every gate as pending until actual evidence is reviewed. Human approval
before paid generation, new dependency execution, publication or external
transmission is separate.

## 日本語

- 原画一致・実寸・動き・質感・再編集可能性を別々に評価する。
- 3Dモデルを必要とする場合、映像・SVG・画像ベースの代理形状を同等扱いしない。
- 原画にない部品や見えない面は推定として明記。
- どのツールでも実行前に隔離環境・素材の権利・依存の安全性を確認し、同一条件でレビューする。
