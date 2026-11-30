#!/bin/sh
# scripts/claude-gpt/preflight.sh
#
# claude-gpt の起動前 preflight 入口。単体実行可能。
#
# Issue #2925 で launcher が upstream Minimal client contract へ縮退したため、この script は
# 接続先診断だけを持つ（旧 launcher の isolated HOME / settings / credential / path 検査は
# 検査対象そのものが無くなったため撤去した）。
#
#   1. （引数なし / --env-only）接続先 server の診断。`launch.sh --check-only` と同一の
#      実装・同一の JSON を返す。ChatGPT subscription 認証は proxy server の所有者の責務
#      であり、この script は認証状態を判定しない。到達性と /v1/models の required model
#      set（gpt-6-sol および gpt-6-luna）だけを接続先 server に対して確認する。
#   2. （--workflow-profile <profile>）旧専用 workflow 診断（分割により廃止、終了コード2）。
#      旧 capability 実装には接続せず、ゲームの標準検証を案内する。
#
# Exit code:
#   0   接続先 server の診断 PASS
#   7   接続先 server の診断失敗（到達不能 / base URL 不正 / required model 不足）。
#       呼び出し元は「実行環境が利用不能」として SKIP（exit 77）へ変換してよい。
#   --workflow-profile 時は 廃止済みのため終了コード2を返す。

SELF_PATH=$0
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$SELF_PATH")" && pwd -P)

if [ "${1:-}" = "--workflow-profile" ]; then
  echo "The repository-specific Agent workflow has been retired; use the game checks in CLAUDE.md." >&2
  exit 2
fi

case "${1:-}" in
  "" | --env-only)
    exec "$SCRIPT_DIR/launch.sh" --check-only
    ;;
  *)
    printf '{"schema":"CLAUDE_GPT_LAUNCH_RESULT_V1","status":"blocked","reason":"unknown_preflight_option","option":"%s"}\n' "$1" >&2
    exit 2
    ;;
esac
