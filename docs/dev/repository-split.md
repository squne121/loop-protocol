# AI 運用資産とゲームの分割

## 方針と出典

管理先は [agent-platform #60](https://github.com/squne121/agent-platform/issues/60) です。2026-11-30の採用方針により、自作 AI 運用基盤の機能完成ではなく、原本保全とゲーム開発の再開を目的に分割しています。新規 Issue の細分化、旧 GO / D15 / Final Gate の再建は行いません。

- 固定移管元: `177c7ff83cc29bdcfafd0b8eaa05b25af7a775bf`。全2,612パスの mode / blob と処置を移管先 PR #143 の一覧へ記録。
- 移管先: [agent-platform PR #143](https://github.com/squne121/agent-platform/pull/143)、`archive/loop-protocol/residual-ai-assets/`。
- [元履歴](https://github.com/squne121/loop-protocol/tree/177c7ff83cc29bdcfafd0b8eaa05b25af7a775bf)と保護タグ `pre-split-agent-platform-20261020` は保持。履歴の書換えはしません。

## ゲーム側に保持するもの

`src/`、ゲーム仕様・プレイテスト記録、ゲーム単体テスト、E2E / component VRT と画像、build / preview / deployment、必要な視覚検証コードを保持します。ディレクトリ名に agent があるだけでは削除せず、ゲーム VRT の resolver と検証は `scripts/agent-ops/` 内に限定残置しています。

秘密情報 guard のコードと deny / ask は変更しません。旧 Task Context、記録・運用 advisory Hook、専用 Skill / Agent 定義、運用ログ処理、retrospective Plugin はゲームの自動探索・実行から分離します。

## 既存ランチャーの限定互換

`scripts/claude-gpt/{launch.sh,lib.sh,repair_proxy.sh,transport_log.py,preflight.sh}` は現行利用を壊さないため残します。標準の起動・接続診断は維持し、旧 `--workflow-profile` 専用診断だけは廃止を明示して停止します。サーバー・OAuth・共有 Remote Ops 設定・別 worktree は変更しません。互換残置を旧運用基盤の開発継続とみなしません。

## 保全と履歴参照の区別

原文を archive したファイル、移管先に同一 blob が存在するファイル、ゲーム側保持、元履歴参照のみのファイルを区別します。元履歴参照のみのものは移管先へ複製済みとは主張しません。環境固有・実行記録・秘密に見える未精査値は新しい公開先へ再複製しない選択です。本物の秘密の検出数ではありません。

この PR の削除は追跡ツリーの整理です。ローカルの実ログ・DB・会話履歴、他の未保存成果、Git 履歴を削除する処理ではありません。archive 内のコードを実行・自動探索へ接続しません。

## 検証と統合

検証は `test-lane-policy.md` に従います。旧記録・契約審査・計測専用テストの撤去と、ゲーム assertion の弱体化を区別します。ゲーム source・画像・E2E / component テストは元 commit と照合します。

公開前の保全確認、PR の CI、merge 後の確認を分けます。両 PR は個別の merge 承認まで未統合であり、この文書の追加だけで分割完了を宣言しません。

## 対象を分離した混在テスト

`test_secret_boundary_contract.py` は秘密情報guard・deny設定の正例/負例を保持し、廃止したsession manifest workflow/schemaだけを対象とする試験を取り外しています。guard本体は元blobと同一です。

`test_deploy_pages_pnpm_setup.py` はPagesのpnpm起動・pin・インストール失敗検出を保持し、廃止したretrospective/記録workflowのconsumer一覧と専用smoke試験を取り外しています。`test_verify_e2e_lane_partition.py` は実ゲームの集合一致・重複防止・preview一回・artifact隔離を保持し、廃止したCI時間計測artifactの試験だけを分離しています。旧版は固定元履歴で参照できます。
