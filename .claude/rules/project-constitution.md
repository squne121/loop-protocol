# ゲーム開発の指針

## 仕様と優先順位

- 全体要件と非ゴール: `docs/product/requirements.md`
- 個別機能の仕様: `docs/product/features/<feature>.md`
- 設計判断の理由: `docs/adr/`
- 現在のフェーズと優先順位: `docs/dev/current-focus.md`、`docs/product/playable-roadmap.md`
- `docs/product/game-overview.md` は概念説明であり、要件正本ではない。
- 仕様の状態（draft / accepted など）を区別する。現在のゲーム開発範囲を不用意に拡大しない。

## 実装と検証

- 状態・描画・システム・UI・保存の責務分離、および固定タイムステップの設計を維持する。
- 個別機能の仕様は既存の YAML フロントマター付き Markdown の形式を維持する。
- ゲームの振る舞いを変更する場合は、関連テストと仕様を必要に応じて更新する。
- 全体要件や MVP 境界が変わる場合は requirements を更新する。重要な設計判断は ADR に残す。
- 通常は `pnpm typecheck`、`pnpm lint`、`pnpm test`、`pnpm build` を実行する。変更に関係する E2E / VRT、プレイテストも利用する。
- 失敗や未実施の検証を成功扱いにしない。

## 作業環境

- 既存のブランチ・worktree・他の作業を保護する。main への直接 push と未承認 merge は行わない。
- 一時ファイルは `tmp/` に置き、既存の Secret 保護・権限境界を維持する。
