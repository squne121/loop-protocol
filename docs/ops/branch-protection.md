# Branch protection の扱い

保護設定と ruleset は GitHub の live 設定が正本です。今回の分割はそれらを変更しません。従来文書で required とされていた `typecheck`、`lint`、`test`、`build`、`python-test` の check 名を実検証付きで保持しています。

ゲーム E2E、VRT、視覚影響検査等の実行結果も PR 判断で確認します。CI が緑であることだけで merge の許可を推定しません。merge / auto-merge、保護設定の変更は明示的な人間判断を要します。

旧 Agent 用 GO / D15 / Final Gate はゲーム側の追加必須条件ではありません。現行の運用は `docs/dev/workflow.md` と `docs/dev/ci-operations.md` を参照してください。
