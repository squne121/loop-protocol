# ゲームの検証レーン

## 通常の検証

- `pnpm typecheck` と `pnpm typecheck:e2e`: ゲーム・E2E の型検査。
- `pnpm lint` と `pnpm lint:docs`: コード・文書・ゲーム仕様参照の検査。
- `pnpm test`: ゲーム単体テストと、ゲーム開発に残した検証補助のテスト。
- `pnpm build` と `pnpm dist:e2e-boundary --mode production --dist dist`: 本番成果物と E2E 専用操作の分離。
- `uv run --locked pytest -q`: 保持したゲーム CI / VRT 補助と秘密情報ガードの回帰検証。

## ブラウザ検証

既存の `playwright.config.ts` と `vitest.visual.config.ts` を正本とします。core / responsive / preview-namespace の分離、保存領域の隔離、`EXPECTED_PR_HEAD_SHA`、画像の比較条件・既存 baseline は維持します。

`pnpm test:e2e`、`pnpm test:vrt`、`pnpm test:vrt:component` は用途別に実行します。GitHub Actions の E2E / component VRT は既存の固定 Playwright コンテナを使います。baseline の無断更新で失敗を解消しません。

## CI の責務

`typecheck` / `lint` / `test` / `build`、`e2e-core` / `e2e-responsive-matrix` / `e2e`、`component-vrt-report`、視覚影響検査、`python-test-core` / `python-test`、`actionlint` を保持します。`python-test` は実際に実行した game/security 回帰の集約です。

旧 Agent の記録・契約審査・Skill・Task Context のテストは、ゲーム CI の対象ではありません。旧計測 pipeline のテストも、それが検証する実装とともに archive または元履歴へ分離します。実際の game test の assertion を削除して成功させることとは区別します。

未実行・skip・環境不一致を成功と扱いません。静的な配線検査、ローカル実行、公開 HEAD の CI、統合後 main の CI は別の証拠です。
