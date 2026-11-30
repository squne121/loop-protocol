# ゲーム CI の運用

`.github/workflows/ci.yml` が検証、`deploy-pages.yml` が既存 Pages / PR preview 配布を担当します。視覚検証の trusted consumer は既存の権限・入力境界を維持します。

CI の対象 HEAD と実 job の終了結果を確認します。古い HEAD の成功を流用せず、skip を無条件の成功へ置換しません。通常の検証失敗は原因を特定して修正します。認証や重要な権限の変更を CI 修復に混ぜません。

required check 名に利用される既存の `typecheck`、`lint`、`test`、`build`、`python-test` を保持します。branch protection / ruleset の実設定は GitHub が正本であり、この文書だけで設定変更済みとは主張しません。分割 PR では設定を変更しません。

旧 Agent 運用の専用ジョブ・dispatch-only 計測 pipeline はゲーム CI から取り外しています。ゲームテスト・E2E/VRT・production/preview の分離は保持します。検証手順は `test-lane-policy.md` を参照してください。
