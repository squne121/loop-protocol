"""Execute the trusted workflow PR lookup with paginated, hermetic GitHub responses."""

from pathlib import Path
import json
import os
import shutil
import subprocess
import sys

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
SHA = "a" * 40
REPO = "owner/game"


@pytest.mark.parametrize("matching_numbers", [[42], [], [42, 43]])
def test_fork_head_lookup_requires_one_exact_open_pr(tmp_path, matching_numbers):
    """GIVEN empty run/commit associations WHEN resolving THEN reject absent or ambiguous heads."""
    jq = shutil.which("jq")
    if jq is None:
        pytest.skip("jq is required to execute the workflow's actual --jq filters")
    workflow = yaml.safe_load((ROOT / ".github/workflows/visual-impact-trusted-consumer.yml").read_text())
    step = next(s for s in workflow["jobs"]["visual-impact-policy-trusted"]["steps"] if s.get("id") == "pr")
    rows = [
        {"number": n, "state": "open", "head": {"sha": SHA}, "base": {"repo": {"full_name": REPO}}}
        for n in matching_numbers
    ]
    # Neither a stale head nor another base repository may satisfy this lookup.
    decoys = [
        {"number": 5, "state": "open", "head": {"sha": "b" * 40}, "base": {"repo": {"full_name": REPO}}},
        {"number": 6, "state": "open", "head": {"sha": SHA}, "base": {"repo": {"full_name": "owner/other"}}},
    ]
    scenario = {
        f"repos/{REPO}/actions/runs/123": {"pull_requests": []},
        f"repos/{REPO}/commits/{SHA}/pulls": [],
        f"repos/{REPO}/pulls?state=open&per_page=100": [decoys, rows],
    }
    for n in matching_numbers:
        scenario[f"repos/{REPO}/pulls/{n}"] = {"head": {"sha": SHA}}
    source = tmp_path / "responses.json"
    source.write_text(json.dumps(scenario))
    stub = tmp_path / "gh"
    stub.write_text(
        f"#!{sys.executable}\n"
        + r"""import json, os, subprocess, sys
args = sys.argv[1:]
endpoint = next(a for a in args if a.startswith("repos/"))
responses = json.load(open(os.environ["STUB_RESPONSES"]))
if endpoint not in responses:
    raise SystemExit("unexpected endpoint: " + endpoint)
with open(os.environ["STUB_CALLS"], "a") as stream:
    stream.write(endpoint + "\n")
value = responses[endpoint]
if "?state=open" in endpoint:
    if "--paginate" not in args:
        raise SystemExit("open PR lookup must read every page")
    pages = value
else:
    pages = [value]
query = args[args.index("--jq") + 1]
for page in pages:
    done = subprocess.run([os.environ["REAL_JQ"], "-r", query], input=json.dumps(page), text=True, capture_output=True)
    sys.stdout.write(done.stdout)
    sys.stderr.write(done.stderr)
    if done.returncode:
        raise SystemExit(done.returncode)
"""
    )
    stub.chmod(0o700)
    output = tmp_path / "output.txt"
    output.touch()
    env = dict(
        os.environ,
        PATH=str(tmp_path) + os.pathsep + os.environ["PATH"],
        RUN_ID="123",
        RUN_HEAD_SHA=SHA,
        REPO=REPO,
        GITHUB_OUTPUT=str(output),
        STUB_RESPONSES=str(source),
        STUB_CALLS=str(tmp_path / "calls.txt"),
        REAL_JQ=jq,
    )
    done = subprocess.run(
        ["bash", "-c", step["run"]], env=env, cwd=tmp_path, text=True, capture_output=True, timeout=20
    )
    result = output.read_text()
    if len(matching_numbers) == 1:
        assert done.returncode == 0, done.stderr
        assert "pr_number=42\n" in result and f"live_head_sha={SHA}\n" in result
    elif not matching_numbers:
        assert done.returncode == 0, done.stderr
        assert "pr_number=\n" in result and "live_head_sha=\n" in result
    else:
        assert done.returncode != 0
        assert "pr_number=" not in result
        assert "ambiguous" in done.stdout.lower()
