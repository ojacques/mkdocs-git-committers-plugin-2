from pathlib import Path


def test_gitlab_setup_example_does_not_use_ci_job_token():
    readme = Path("README.md").read_text(encoding="utf-8")
    setup = readme.split("## Setup", 1)[1].split("## Counting Contributors", 1)[0]
    assert 'token: !ENV ["CI_JOB_TOKEN"]' not in setup
    assert 'token: !ENV ["MKDOCS_GIT_COMMITTERS_APIKEY"]' in setup
    assert "CI_JOB_TOKEN" in setup
