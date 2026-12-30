# 3D Studio Agent Workbench

Eight upstream projects organized by input, output, permission boundaries and quality gates. **A non-executing evaluation kit, not an integrated product.** No upstream project has been installed or run for this catalog.

[日本語](README.ja.md) · [Evaluation](docs/EVALUATION.md) · [Safety](docs/SAFETY.md) · [3D foundation annex: 20 references](docs/3D_FOUNDATION.md)

## Eight-tool map

| Upstream / pinned README | Role | License | Scope and limits |
|---|---|---|---|
| [f/face-3d-skill](https://github.com/f/face-3d-skill/blob/f2d8aeb45880bd6db8da3d07c8a6f8607aa48f6a/README.md) | capture | MIT | Phone footage → expressive web head; optional Blender file. Only one adult tested upstream; approximate likeness, no lip sync. Face contact sheets go to Claude; consent and explicit approval before any upload. ICT and other model terms separate. |
| [EddizEge/nobody](https://github.com/EddizEge/nobody/blob/285b40c7970913da2d9d978711de83ea645ffe45/README.md) | interaction | MIT | Procedural fictional human demo in a browser. Not a general capture pipeline; portrait measurements and measuring scripts not included; upstream says page sends nothing; verify network and device performance. |
| [Nyxera0x/cutaway](https://github.com/Nyxera0x/cutaway/blob/5d8f1c6efe0ed65a8fc7647a7a2a3ee9fbb4d20a/README.md) | model | MIT | Reference picture interpreted into a code-built explodable three.js object. Inferred parts, not engineering CAD or measured reconstruction. Reference image may reach model provider. Use inert non-weapon objects only; still review before animation. |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md) | explain | MIT | Interactive isometric diagrams in SVG; optional WebGL and beta 3D. Not general 3D modeling, people anatomy or exact maps. 3D beta; gallery sharing needs separate approval. |
| [dannystuart/sketch-to-3d](https://github.com/dannystuart/sketch-to-3d/blob/7c471f0a7ec0d88ec7037985774c2dbe4e400078/README.md) | present | MIT | Existing 3D model → sketch draw-on and render reveal video/web. Direction is 3D→sketch, not 2D sketch→mesh. Inspect transparency, imported assets and browser output. |
| [egeozin/open-scenes](https://github.com/egeozin/open-scenes/blob/d02d4e110444ad64c0930fad98c2be6a3312b549/README.md) | world | MIT | Image-based browser world with 3D proxies and simulated additions. Static image pixels retained; not general full 3D. Viewing uses no API key but asset download and custom stages may use cloud APIs; bundle rights separate. |
| [samyost1/3dicon](https://github.com/samyost1/3dicon/blob/2517b79807859b0e9034d4d384b008008addbce4/README.md) | present | MIT | Prompt → looping transparent animated WebP icon, not editable mesh. Image/video APIs incur cost and send prompts/assets. Verify alpha and loop, do not assume original or licensed results automatically. |
| [TiElixir/blender-anything](https://github.com/TiElixir/blender-anything/blob/04adc9f1490c1af231711d3dea0bd6f707900f00/README.md) | capture | MIT | Phone video → calibrated approximate Blender scene, evidence and guesses. Agent sees footage frames; provider privacy applies. Scale needs known length, unseen details guessed. No one-click or measurement certification. |

**Important:** Sketch to 3D starts from an existing 3D model, not from a sketch. Anatomy is a technical illustration skill, not human-anatomy modeling. 3dicon produces animated WebP, not an editable 3D mesh.

## Review plans

```mermaid
flowchart LR
  A[Authorized inputs] --> B[Candidate review]
  B --> C[Isolated execution after approval]
  C --> D[Evidence and human review]
  D --> E[Approved asset exchange]
  D --> F[Reject or iterate]
```

Python 3.11 or newer; standard library only.

```sh
python workbench.py validate
python workbench.py sources
python workbench.py plan --profile character --local-only
python workbench.py plan --profile object
python workbench.py plan --profile presentation
python workbench.py plan --profile environment --local-only
python -m unittest discover -s tests -v
```

The [source lock](sources.lock.json) records pinned main README revisions and latest stable-release metadata when available (2 releases; 6 have no GitHub latest stable release). The MIT code licenses do not automatically cover external models, textures, service terms, or user assets. Handoffs, compatibility and performance are unverified. A local-only plan still requires review; it is not an offline guarantee.
