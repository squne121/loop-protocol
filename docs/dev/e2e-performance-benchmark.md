# E2E 性能計測の扱い

通常のゲーム検証は `test-lane-policy.md` と `playwright.config.ts` に従います。core / responsive / preview-namespace の実テストは保持します。

旧 dispatch-only ベンチマーク・reliability / close-evidence publication pipeline は、リポジトリ分割により通常 CI から外しました。旧測定契約は [固定した元履歴](https://github.com/squne121/loop-protocol/tree/177c7ff83cc29bdcfafd0b8eaa05b25af7a775bf/docs/dev/e2e-performance-benchmark.md) に残っています。旧契約の全達成や新しい計測基盤の完成を、ゲーム開発の前提にしません。

具体的な性能問題が出たときは、対象の実行環境・比較条件・反復数・欠測を明記して測定し、正しさの検証と性能主張を区別します。
