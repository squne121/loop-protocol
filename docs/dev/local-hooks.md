# ローカル Hook

`prek.toml` の既存 staged TS/JS lint 設定を保持します。新規インストールやローカル Git 設定の変更は分割作業では行いません。通常の検証は `pnpm lint` と CI で実行できます。

Claude Code の repository-local Hook は既存 `secret_boundary_guard.sh` による秘密情報保護を保持します。元の deny / ask 設定を緩和しません。旧 Task Context、session manifest、運用 advisory の自動実行は取り外しています。

本設定を変更するときは現在の実効 permission と既存作業への影響を確認します。拒否された操作を別の tool / session / backend で迂回しません。
