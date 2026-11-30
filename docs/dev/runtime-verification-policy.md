# ゲーム動作検証

ゲームの入力・状態遷移・描画・保存の検証は、関連する単体テスト、Playwright E2E、VRT、必要なプレイテストで行います。実機確認が必要な変更について、fixture や CI 起動だけを実機成功と扱いません。

検証は対象 commit、実際のコマンド、結果と終了コード、未確認事項を報告します。skip、環境不足、未実行は成功ではありません。画像差分の基準は `visual-baseline-registry.md`、レーンは `test-lane-policy.md` を参照してください。

旧 AI Agent の起動・証跡・permission 観測・Final Gate を、ゲームの動作検証へ追加要求しません。旧文書と実装の保存先は `repository-split.md` を参照してください。
