# LOOP_PROTOCOL

TypeScript / Vite で開発するゲームのリポジトリ。ゲームの品質とプレイ体験を優先する。

- 全体要件・非ゴールは `docs/product/requirements.md`、個別仕様は `docs/product/features/`、設計判断は `docs/adr/` を参照する。
- 現在の優先順位は `docs/dev/current-focus.md`、プレイ可能な範囲は `docs/product/playable-roadmap.md` を確認する。
- 対象ディレクトリの指示に従い、変更を必要な範囲に限定する。既存の作業・ブランチ・未コミット差分を保護する。
- Claude Code の標準機能を使い、必要に応じてテストや独立レビューを行う。
- 基本検証は `pnpm typecheck`、`pnpm lint`、`pnpm test`、`pnpm build`。画面・入力・描画の変更では関連する E2E / VRT も確認する。
- Secret を読み出したりコミットしたりしない。`VITE_*` に機密値を設定しない。`docs/dev/secret-policy.md` の現行の保護境界を維持する。
- main への直接 push や未承認 merge は行わない。
