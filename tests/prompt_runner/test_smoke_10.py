"""F9 — Prompt Runner smoke (D-4 part 1: 10 representative prompts).

Manifest was regenerated 2026-05-08 against actual prompt files (DF-2/DF-3
resolved); manifest-comparison tests now run strict.
"""

import hashlib
import json
from pathlib import Path

import pytest

pytestmark = pytest.mark.prompt_runner


SMOKE_INDICES = [1, 2, 27, 50, 51, 75, 99, 100, 109, 110]


def _load_manifest(forked_project: Path) -> list:
    return json.loads(
        (forked_project / "prompt-runner" / "manifest.json").read_text(encoding="utf-8")
    )


def test_manifest_has_110_entries(forked_project):
    entries = _load_manifest(forked_project)
    assert len(entries) == 110, f"manifest size: {len(entries)} (expected 110)"


@pytest.mark.parametrize("idx", SMOKE_INDICES)
def test_smoke_prompt_file_present(forked_project, idx):
    entries = _load_manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    assert p.exists(), f"prompt {idx} ({entry['file']}) missing"
    assert p.stat().st_size > 0, f"prompt {idx} is empty"


@pytest.mark.parametrize("idx", SMOKE_INDICES)
def test_smoke_clear_flag_consistent_with_content(forked_project, idx):
    entries = _load_manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    text = p.read_text(encoding="utf-8").strip()
    if entry["is_clear"]:
        assert text == "/clear", f"prompt {idx} flagged is_clear but content: {text!r}"
    else:
        assert text != "/clear", f"prompt {idx} not flagged but content is /clear"


@pytest.mark.parametrize("idx", SMOKE_INDICES)
def test_smoke_prompt_hash_matches_manifest(forked_project, idx):
    entries = _load_manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    actual_sha = hashlib.sha256(p.read_bytes()).hexdigest()
    assert actual_sha == entry["sha256"], (
        f"prompt {idx} ({entry['file']}) sha256 mismatch — "
        f"manifest may have drifted again"
    )


@pytest.mark.parametrize("idx", SMOKE_INDICES)
def test_smoke_prompt_byte_count_matches(forked_project, idx):
    entries = _load_manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    assert p.stat().st_size == entry["byte_count"]


@pytest.mark.parametrize("idx", SMOKE_INDICES)
def test_smoke_prompt_char_count_matches(forked_project, idx):
    entries = _load_manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    assert len(p.read_text(encoding="utf-8")) == entry["char_count"]
