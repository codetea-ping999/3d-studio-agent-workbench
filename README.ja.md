# 3D Studio Agent Workbench

8つの上流リポジトリを、入力・出力・権限・品質検証の観点で整理します。**統合製品ではなく、実行しない評価キット**です。上流は未導入・未実行です。

[English](README.md) · [評価手順](docs/EVALUATION.md) · [安全性](docs/SAFETY.md) · [3D制作基盤20件](docs/3D_FOUNDATION.md)

## 8ツールの位置づけ

| 上流・固定README | 役割 | ライセンス | 要点・制約 |
|---|---|---|---|
| [f/face-3d-skill](https://github.com/f/face-3d-skill/blob/f2d8aeb45880bd6db8da3d07c8a6f8607aa48f6a/README.md) | capture | MIT | 顔動画から表情付きWeb頭部、任意でBlenderファイル。 本人同意必須。Claudeへの顔画像送信あり。1人での上流試験のみ、近似・リップシンクなし。 |
| [EddizEge/nobody](https://github.com/EddizEge/nobody/blob/285b40c7970913da2d9d978711de83ea645ffe45/README.md) | interaction | MIT | 架空の人物を操作するブラウザ実演。 任意の顔変換ではない。元の顔測定素材・測定スクリプトなし。WebGPUと通信有無を実測。 |
| [Nyxera0x/cutaway](https://github.com/Nyxera0x/cutaway/blob/5d8f1c6efe0ed65a8fc7647a7a2a3ee9fbb4d20a/README.md) | model | MIT | 参照画像をコードで組み立て、分解表示するthree.jsオブジェクト。 推定形状でありCAD・寸法保証なし。モデル提供者への参照送信に注意。非兵器の静的な物体で検証。 |
| [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/README.md) | explain | MIT | SVG等角図解、任意WebGL・3Dベータ。 汎用3Dモデル・人体解剖・正確な地図ではない。3Dはベータ、公開は別承認。 |
| [dannystuart/sketch-to-3d](https://github.com/dannystuart/sketch-to-3d/blob/7c471f0a7ec0d88ec7037985774c2dbe4e400078/README.md) | present | MIT | 既存3Dモデルからスケッチ描画→完成レンダー映像／Web。 逆方向のツール。2Dスケッチ→メッシュではない。透過・読み込み・出力を確認。 |
| [egeozin/open-scenes](https://github.com/egeozin/open-scenes/blob/d02d4e110444ad64c0930fad98c2be6a3312b549/README.md) | world | MIT | 画像ベースのブラウザ空間、3D代理形状とシミュレーション。 静的背景は元画像。完全な3D再構成ではない。閲覧と有償・外部API構築を区別。 |
| [samyost1/3dicon](https://github.com/samyost1/3dicon/blob/2517b79807859b0e9034d4d384b008008addbce4/README.md) | present | MIT | プロンプトから透明背景のループWebPアイコン。メッシュではない。 外部画像・動画APIの送信・課金。透過・ループ、素材権利を確認。 |
| [TiElixir/blender-anything](https://github.com/TiElixir/blender-anything/blob/04adc9f1490c1af231711d3dea0bd6f707900f00/README.md) | capture | MIT | 動画から近似Blender空間、較正・測定・推定の記録。 室内動画・地図の機密性に注意、エージェントがフレームを見る。既知寸法を用い、見えない部分は推定。 |

**注意:** Sketch to 3Dは名称とは逆に、既存3Dモデル→スケッチ演出です。Anatomyは人体解剖モデル生成ではなく、等角図解のスキルです。3diconはアニメWebPを出すもので、編集可能な3Dモデルではありません。

## 評価プラン

```mermaid
flowchart LR
  A[Authorized inputs] --> B[Candidate review]
  B --> C[Isolated execution after approval]
  C --> D[Evidence and human review]
  D --> E[Approved asset exchange]
  D --> F[Reject or iterate]
```

Python 3.11以上。標準ライブラリのみ。

```sh
python workbench.py validate
python workbench.py sources
python workbench.py plan --profile character --local-only
python workbench.py plan --profile object
python workbench.py plan --profile presentation
python workbench.py plan --profile environment --local-only
python -m unittest discover -s tests -v
```

固定SHA・README・取得時点の最新安定リリース（2件、6件はGitHub latest stableなし）を [sources.lock.json](sources.lock.json) に記録。コードMITは外部モデル・テクスチャ・提供サービス・利用者の入力素材に一律適用されません。個々の連携や互換性・性能は未確認です。ローカル限定プランで候補がreview-requiredでもオフライン保証ではありません。
