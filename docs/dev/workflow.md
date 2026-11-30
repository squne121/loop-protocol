# ゲーム開発ワークフロー

対象はゲーム本体・仕様・必要な検証です。汎用 AI 運用資産の処置は [repository-split.md](repository-split.md) を参照してください。

## 作業の入口

`AGENTS.md`、`CLAUDE.md`、対象ディレクトリの指示を読み、`ssot-registry.md` から関連するゲーム仕様を確認します。ユーザーの現行指示と対象 Issue / PR が作業範囲の根拠です。

既存 tracker を利用し、作業分割だけを理由に Issue を増やしません。専用 branch / worktree で作業し、他担当の未コミット差分を保護します。通常の Git と Claude Code 等の標準機能を利用します。旧 issue-refinement-loop、Contract Snapshot、GO、D15、Final Gate は、この repository の開発開始・完了条件ではありません。

## 分担と統合

ChatGPT等の調整担当が目的・正本・範囲・検証を整理します。独立した実装は別 worktree に分け、共有ファイルは統合担当を一本化します。単純な調査や機械的比較を Agent へ再委任する必要はありません。

ゲームの振る舞いを変える場合は関連する仕様とテストも更新します。全担当の結果を回収し、統合した差分に必要な検証を実行します。実装者の説明だけで独立レビューを代替しません。

## 検証と公開

基本検証は `pnpm typecheck`、`pnpm lint`、`pnpm test`、`pnpm build` です。画面・入力・描画への変更は関連 E2E / VRT も確認します。詳細は [test-lane-policy.md](test-lane-policy.md) を参照してください。

通常 commit、非 force push、Draft PR、CI 確認を作業範囲内で行います。実行結果・未検証・既知の制約を区別します。merge / auto-merge、force push、認証操作、権限拡大、不可逆 cleanup は個別の人間判断を要します。テスト失敗や記法修正だけを理由に方針承認を繰り返しません。
