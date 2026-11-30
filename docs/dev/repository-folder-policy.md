# ゲーム repository の配置

`src/` はゲーム実装、`tests/` はゲームと必要な開発補助の検証、`docs/product/`・`docs/playtest/`・`docs/adr/` は仕様・検証記録・設計判断です。`scripts/` はゲーム build / test / preview に必要な補助を置きます。

一時作業は Git 管理対象外の `tmp/` に置きます。既存 worktree、未保存差分、ローカルログ・DB・session 履歴を勝手に削除しません。`node_modules/`、build 出力、ブラウザ検証の一時出力もソースへ追加しません。

`.claude/` は小さなゲーム指示と既存の秘密情報ガードを保持します。旧汎用 Skill / Agent / 記録機構はここへ復元しません。`scripts/claude-gpt/` の現行ランチャー互換部分は切替確認まで限定残置します。処置一覧は `repository-split.md` を参照してください。
