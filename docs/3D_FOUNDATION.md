# 3D foundation annex / 3D制作の基盤20件

[Fixed evidence / 固定ソース](../3d-foundation.lock.json) · [Original 8-tool workbench / 既存8件](../README.md)

**Documentation only. No tool installation, model download, media fetch, inference, CAD run or performance benchmark.**

The supplied post mixes coding agents, skills, actual modeling/mesh tools, reconstruction models, CAD libraries, physics systems and Gaussian splat software. Those are distinct layers, not twenty interchangeable engines. All 20 titles matched a public repository by name/owner; the fixed metadata and README commits are in the annex. We do not validate promotional aggregate stars, percentages of agent capabilities, universally good geometry, instant execution or package sizes. Upstream claims and tested hardware are explicitly labeled as such, not our measurements.

共有リスト20件を名称・所有者で照合し、固定コミットのREADME・ライセンス文書・一部の公式セットアップ資料・公開モデルメタデータを確認しました。導入、重み取得、推論、CAD・物理実行、素材・音楽取得、実測はしていません。宣伝の合算stars数、能力利用率、即時生成、形状品質・実行容量の保証は未検証です。

## Tool layers / 役割別の20件

| # | Reference | Purpose / 用途 | Documented requirement or boundary / 確認条件 |
|---:|---|---|---|
| 1 | Claude Code | Agent orchestration / エージェント | Proprietary terms, not OSS geometry |
| 2 | Anthropic Skills | Reusable instructions / 指示集 | Individual skill conditions |
| 3 | MCP Servers | Example MCP integrations / 参照MCP | Reference servers, not universal production access |
| 4 | Blender MCP | Edit Blender scenes / Blender操作 | Blender3.0+, Python3.10+, uv; arbitrary code/safety review |
| 5 | Sculta | Scripted shape/preview / B-rep形状 | No GPU needed per README; native/WASM sizes and format support differ |
| 6 | Infinigen | Procedural objects/worlds / 手続き生成 | CPU terrain supported Mac ARM per docs; CUDA terrain not Mac ARM |
| 7 | Hunyuan3D-2 | Shape and texture / 形状と質感 | Upstream 6 GB shape, 16 GB total; custom license |
| 8 | TRELLIS.2 | Textured/PBR mesh / PBRメッシュ | Linux tested, NVIDIA >=24GB, CUDA12.4 recommended |
| 9 | SAM 3D Objects | Masked-object reconstruction / 画像対象再構成 | Linux64, NVIDIA >=32GB, gated weights |
| 10 | TripoSR | Single-image mesh / 単一画像メッシュ | Default ~6GB VRAM upstream |
| 11 | PartCrafter | Separate parts / 部品別生成 | CUDA >=8GB generation; model-specific terms |
| 12 | UniRig | Skeleton and skin weights / 骨格・重み | CUDA >=8GB generation; deformation review |
| 13 | OpenSCAD | Solid education fixtures / ソリッド教材 | GPL text/CGAL exception; actual topology test |
| 14 | CadQuery | Parametric CAD / パラメトリックCAD | OCP/OCCT; README pip Python3.9–3.12 |
| 15 | build123d | Python B-rep / Python CAD | OCCT/runtime and export checks |
| 16 | Manifold | Robust mesh booleans / メッシュ処理 | Bindings/build; malformed geometry not guaranteed |
| 17 | three.js | Browser rendering / Web描画 | WebGL/WebGPU device support; pinned dev branch is not stable |
| 18 | Genesis | Educational simulation / 一般教育用物理 | Python >=3.12,<3.15, backend-specific limits |
| 19 | SuperSplat | Browser splat editing / Splat編集 | Node 20.19+ for development, browser |
| 20 | gsplat | CUDA Gaussian rasterization / Splat描画基盤 | CUDA, pinned README PyTorch>=2.7 |

Entries 1–3 overlap the Claude Code tools catalog, and 4 overlaps the GameDev catalog. They are cross-references, not extra installation requests. Eight original sources, CLI behavior and tests stay unchanged. For every entry, the JSON annex records exact README SHA, license evidence, documented requirements, limits and artifact/weight review status. Model hub entries are only public API metadata with fixed model card revisions and license tags, not verified weight integrity or license grants.

## Choosing the first trial / 最初の試験を絞る

Do not adopt twenty components at once. For a small original fictional character or inert household object, compare one CPU-friendly shape route (Sculta candidate), one existing Blender verification route (manual or separately authorized MCP), and **only then** one image-to-mesh model if the hardware and exact license fit. Measure existing quality first.

For hardware with 16 GB discrete VRAM, TRELLIS.2 is below its published minimum; SAM 3D Objects is also below its minimum. Hunyuan3D-2's reported 16 GB combined requirement leaves no headroom at that capacity. TripoSR (~6 GB) and PartCrafter/UniRig (>=8 GB) are *candidates*, not proven successful runs. For a 24 GB GPU, TRELLIS.2's numerical threshold is met but driver/device/peak memory remain unproved, and SAM still requires 32 GB. Mac unified memory is not interchangeable with NVIDIA CUDA VRAM; no CUDA model has been verified on Mac. Infinigen documents a CPU terrain route for Mac ARM, and Sculta documents CPU operation. Confirm actual idle GPU allocation, software versions and thermal/compute budget **before** running a separately authorized test.

最初は既存形状の検証、CPU候補、必要なら画像→メッシュ候補の一つずつ。16GB VRAMではTRELLIS.2・SAMの記載最小条件未満、Hunyuan3D-2の計16GBには余裕がありません。24GBでもTRELLIS.2の個別GPU実動は未確認、SAM条件未満。TripoSR・PartCrafter・UniRigは容量上の候補にとどめ、実際の環境・ライセンス・依存検証を優先。Mac統合メモリをCUDA VRAMと同一視しません。

```mermaid
flowchart TD
  A[Original reference] --> B[Select one geometry route]
  B --> C{Mesh or splat?}
  C -->|Mesh| D[Shape + editable parts review]
  C -->|Splat| E[View and scene representation review]
  D --> F[Materials and optional rig review]
  E --> G[Independent format and quality gates]
  F --> G
  G --> H{Measured quality and rights pass?}
  H -->|No| B
  H -->|Yes| I[Separate integration approval]
```

## Proposed quality gates / 合格条件（提案）

| Gate | Evidence / 証跡 | Not a pass / 不合格 |
|---|---|---|
| Source & rights | Original/consented references; exact license/weight revision/dependency rights. 原画・重み・依存・素材条件を記録。 | Unknown permission, unreviewed upload/download, unbounded spending |
| Reference fidelity | Same-camera front/side/back comparisons, calibrated scale, contour overlap, landmark error; report observed vs inferred geometry. 三方向投影・輪郭とランドマーク誤差を記録。 | Nice-looking render alone; wrong outline, parts or measured ratios |
| Geometry | Editable parts, topology, closed/open surface intention, nonmanifold/degenerate faces and import/export roundtrip. 編集可能パーツ、位相、意図と形式往復確認。 | Rendering success treated as topology or manufacturability proof |
| Materials | Texture/UV/PBR consistency with known original reference, Beauty and Clay under fixed light/camera. 素材とClay条件を固定。 | Visual appearance hiding malformed shapes |
| Rigging | Inspect hierarchy, weights and benign motion/deformation without drift or clipping. ボーン階層、ウェイト、無害な変形。 | Skeleton exists but deformation not checked |
| Web | Actual frame times, memory, import/export and target browser/device. 実フレーム間隔・容量・読み書き。 | 4K advertising treated as frame-rate assurance |
| Splat | View consistency, reconstruction holes, asset size and allowed capture. 視点整合・欠損・容量。 | Splat visual appearance assumed to be editable CAD/mesh |
| Educational CAD/physics | Harmless inert shape or basic simulation fixture, compare intended dimensions/states to independent known values. 無害教材の寸法・状態を検算。 | Certification, real actuation, safety or manufacturing claim from demo |

Separate measured technical QA from creative quality and final human approval. Do not expand models or install additional services until a small experiment demonstrates improvement.

## License and access gates / ライセンス・接続の注意

- Claude Code's pinned license reserves rights; Anthropic Skills have per-skill licenses, and the MCP Servers repository has a transition/mixed license. A publicly readable repository is not automatically freely redistributable.
- Current Blender MCP uses GPL-3.0-or-later (MIT through 2.3.4); default arbitrary Python and baseline usage telemetry require isolation and opt-out review. Tool/host approvals and optional external services remain separate.
- Hunyuan3D-2 has custom territory/use conditions, and SAM code/checkpoints have the custom SAM License and gated access. Do not classify either as standard permissive OSS just because code is visible.
- TRELLIS.2 and TripoSR upstream state MIT code/model; dependencies/assets remain separate. PartCrafter and UniRig HF metadata report MIT weights, but referenced background-removal/dataset assets are separate. Check actual terms at reviewed revisions before fetching bytes.
- OpenSCAD / CAD / physics / splat references are for benign education and creative workflows, not weapons fabrication, real actuation, or physical safety assurance.
- No external account actions, personal photo or scan upload, model downloads, sample media or soundtrack activity. Use a separate approved environment for actual tests; no live Studio or agent profile changes.
