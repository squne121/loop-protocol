"""Regression checks for the retained game CI after the repository split."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def _jobs():
    return yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text())["jobs"]


def test_unit_lane_installs_uv_before_python_backed_visual_tests():
    """GIVEN retained Node tests invoke uv WHEN CI runs THEN uv is installed first."""
    source = (ROOT / "tests/agent-ops/resolve-visual-impact-registry-union.test.ts").read_text()
    assert "'uv'" in source or '"uv"' in source
    steps = _jobs()["test"]["steps"]
    setup = [i for i, step in enumerate(steps) if step.get("uses") == "./.github/actions/setup-python-uv"]
    test = next(i for i, step in enumerate(steps) if step.get("run", "").strip() == "pnpm test")
    assert len(setup) == 1 and setup[0] < test


def test_negative_control_download_uses_its_upload_id_and_fails_without_proof():
    """GIVEN a new upload WHEN downloading THEN use its immutable ID, not a name lookup."""
    steps = _jobs()["component-vrt-report"]["steps"]
    upload = next(s for s in steps if s.get("id") == "upload-negative-control-attachments")
    download = next(s for s in steps if s.get("with", {}).get("path") == "negative-control-download")
    assert upload["with"]["if-no-files-found"] == "error"
    assert upload["with"]["include-hidden-files"] is True
    assert "github.run_attempt" in upload["with"]["name"]
    assert download["with"]["artifact-ids"] == "${{ steps.upload-negative-control-attachments.outputs.artifact-id }}"
    assert "name" not in download["with"]
    assert "steps.upload-negative-control-attachments.outputs.artifact-id != ''" in download["if"]
    proof = next(s for s in steps if s.get("id") == "verify-negative-control-attachments")
    assert "always()" in proof["if"]
    assert "negative-control-download/**/*-actual-*.png" in proof["run"]
    assert "negative-control-download/**/*-diff-*.png" in proof["run"]
    assert "exit 1" in proof["run"]
    assert steps.index(upload) < steps.index(download) < steps.index(proof)


def test_visual_policy_downloads_the_manifest_id_from_its_provider_job():
    """GIVEN a manifest output WHEN evaluating THEN select that exact provider artifact."""
    job = _jobs()["visual-impact-policy"]
    assert "component-vrt-report" in job["needs"]
    step = next(s for s in job["steps"] if s.get("id") == "download-evidence-manifest")
    assert step["with"]["artifact-ids"] == "${{ needs.component-vrt-report.outputs.vrt_evidence_artifact_id }}"
    assert "name" not in step["with"]
    assert "vrt_evidence_artifact_id != ''" in step["if"]


def test_component_vrt_checkout_matches_the_reported_pr_head():
    """GIVEN PR-head evidence WHEN testing THEN checkout that head, not a merge ref."""
    job = _jobs()["component-vrt-report"]
    checkout = next(s for s in job["steps"] if s.get("uses", "").startswith("actions/checkout@"))
    assert checkout["with"]["persist-credentials"] is False
    assert checkout["with"]["ref"] == "${{ github.event.pull_request.head.sha || github.sha }}"


def test_pages_and_preview_install_uv_before_retained_tests():
    """GIVEN deployment repeats unit tests WHEN running THEN install their Python tool."""
    jobs = yaml.safe_load((ROOT / ".github/workflows/deploy-pages.yml").read_text())["jobs"]
    for name in ("deploy-main", "deploy-pr"):
        steps = jobs[name]["steps"]
        test = next(i for i, step in enumerate(steps) if step.get("run", "").strip() == "pnpm test")
        setup = [i for i, step in enumerate(steps) if step.get("uses") == "./.github/actions/setup-python-uv"]
        assert len(setup) == 1 and setup[0] < test, name


def test_retained_python_lane_keeps_lint_and_lock_validation():
    """GIVEN Python game support remains WHEN validating THEN keep lint and lock checks."""
    steps = _jobs()["python-test-core"]["steps"]
    commands = "\n".join(s.get("run", "") for s in steps)
    assert "uv run --locked ruff check ." in commands
    assert "uv lock --check" in commands


def test_negative_control_retry_is_bounded_and_keeps_exact_artifact_identity():
    """GIVEN artifact-list propagation lag WHEN retrying THEN keep the upload ID and fail closed."""
    steps = _jobs()["component-vrt-report"]["steps"]
    downloads = [s for s in steps if s.get("with", {}).get("path") == "negative-control-download"]
    assert len(downloads) == 3
    for n, step in enumerate(downloads, 1):
        assert step["id"] == f"download-negative-control-{n}"
        assert step["with"]["artifact-ids"] == "${{ steps.upload-negative-control-attachments.outputs.artifact-id }}"
        assert "name" not in step["with"]
        assert step.get("continue-on-error", False) is (n < 3)
        if n > 1:
            assert f"steps.download-negative-control-{n - 1}.outcome == 'failure'" in step["if"]
    waits = [s for s in steps if s.get("id", "").startswith("wait-negative-control-")]
    assert [s["run"] for s in waits] == ["sleep 5", "sleep 10"]
    for n, step in enumerate(waits, 1):
        assert f"steps.download-negative-control-{n}.outcome == 'failure'" in step["if"]
    proof = next(s for s in steps if s.get("id") == "verify-negative-control-attachments")
    assert steps.index(downloads[-1]) < steps.index(proof)
    assert "exit 1" in proof["run"]
