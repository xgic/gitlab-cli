"""A failed compose ps reports the Compose error."""

from __future__ import annotations

from xgic.cli.gitlab.compose import ComposeError, ComposeRunner
from xgic.cli.gitlab.config import GitLabOpsConfig


class _Proc:
    def __init__(self, code: int, stdout: str = "", stderr: str = "") -> None:
        self.returncode = code
        self.stdout = stdout
        self.stderr = stderr


def _config() -> GitLabOpsConfig:
    return GitLabOpsConfig(
        compose_file="/opt/apps/gitlab/docker-compose.yml",
        project_name="gitlab-xgic-net",
        gitlab_service="gitlab-ee",
        xgic_service="xgic-gitlab",
        backup_dir="/var/backups/xgic/gitlab",
        gitlab_url=None,
        token=None,
        dry_run=False,
    )


def test_failed_compose_ps_reports_the_error() -> None:
    runner = ComposeRunner(_config())

    def run(*_args: str, check: bool = False, capture: bool = True) -> _Proc:
        return _Proc(1, stderr="open docker-compose.yml: no such file or directory")

    runner.run = run  # type: ignore[method-assign]
    try:
        runner.running_services()
    except ComposeError as exc:
        assert "no such file or directory" in str(exc)
    else:
        raise AssertionError("compose failure was treated as no services")
