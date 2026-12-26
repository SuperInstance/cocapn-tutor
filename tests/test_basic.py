"""Regression tests for the tutor demo entry points and TutorVM behaviour.

Covers the CI failure that motivated this suite: `python demo.py` failed
because demo.py did not exist, and `cocapn_tutor_flux.main` (referenced by
`__main__.py` and pyproject's `cocapn-tutor` console script) did not exist.
"""
import subprocess
import sys
from pathlib import Path

import cocapn_tutor_flux
from cocapn_tutor_flux import first_mud, main, submit_tile

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_flux_module_exports_main():
    """pyproject `[project.scripts]` and `__main__.py` depend on this symbol."""
    assert callable(cocapn_tutor_flux.main)


def test_main_demo_runs_and_returns_zero(capsys):
    assert main() == 0
    out = capsys.readouterr().out
    assert "=== FLUX-enhanced TUTOR Demo ===" in out
    assert "Transcript:" in out


def test_demo_py_script_runs_under_python():
    """CI runs `python demo.py` verbatim; this guards that exact path."""
    result = subprocess.run(
        [sys.executable, "demo.py"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert "=== FLUX-enhanced TUTOR Demo ===" in result.stdout


def test_compiled_units_have_bytecode():
    assert len(first_mud._flux_bytecode) > 0
    assert len(submit_tile._flux_bytecode) > 0
    assert first_mud._level == "Recruit"


def test_unit_execution_returns_assessment():
    result = first_mud(student_input="harbor, forge, tide-pool")
    assert "cycles" in result
    assert result["regs"][14] > 0  # XP awarded
    assert any(e.get("type") == "witness" for e in result["transcript"])
