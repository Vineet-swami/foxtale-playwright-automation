from __future__ import annotations

import os
import re
from pathlib import Path

import pytest

pytest_plugins = ["foxtale_automation.fixtures"]


def _artifact_dir(config: pytest.Config) -> Path:
    configured_dir = os.getenv("RUN_ARTIFACT_DIR")
    if configured_dir:
        path = Path(configured_dir)
    else:
        path = Path(config.rootpath) / "artifacts" / "manual_run"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _safe_name(nodeid: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", nodeid)


def pytest_configure(config: pytest.Config) -> None:
    config._foxtale_results = []
    artifact_dir = _artifact_dir(config)
    config._foxtale_artifact_dir = artifact_dir
    (artifact_dir / "screenshots").mkdir(parents=True, exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        item.config._foxtale_results.append(
            {
                "nodeid": item.nodeid,
                "outcome": report.outcome,
                "duration_s": round(report.duration, 2),
            }
        )

    if report.when != "call" or not report.failed:
        return

    page = item.funcargs.get("page") or item.funcargs.get("authenticated_page")
    if page is None:
        return

    screenshot_dir = item.config._foxtale_artifact_dir / "screenshots"
    screenshot_path = screenshot_dir / f"{_safe_name(item.nodeid)}.png"
    try:
        page.screenshot(path=str(screenshot_path), full_page=True)
        report.sections.append(("screenshot", str(screenshot_path)))
    except Exception as exc:
        report.sections.append(("screenshot_error", f"Could not capture screenshot: {exc}"))


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    artifact_dir = session.config._foxtale_artifact_dir
    results = getattr(session.config, "_foxtale_results", [])
    total = len(results)
    passed = sum(1 for result in results if result["outcome"] == "passed")
    failed = sum(1 for result in results if result["outcome"] == "failed")
    skipped = sum(1 for result in results if result["outcome"] == "skipped")

    summary_lines = [
        "Foxtale hourly test summary",
        f"Exit status: {exitstatus}",
        f"Total tests: {total}",
        f"Passed: {passed}",
        f"Failed: {failed}",
        f"Skipped: {skipped}",
        "",
        "Per-test results:",
    ]

    if results:
        for result in results:
            summary_lines.append(
                f"- {result['outcome'].upper():7} {result['nodeid']} ({result['duration_s']}s)"
            )
    else:
        summary_lines.append("- No test call results were recorded.")

    summary_path = artifact_dir / "summary.txt"
    summary_path.write_text("\n".join(summary_lines) + "\n", encoding="utf-8")
