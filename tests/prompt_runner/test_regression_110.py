"""F9 — Prompt Runner regression (D-4 part 2: ALL 110 prompts).

Per absolute-standard ① no sampling. Each of 110 prompts is tested. Two
families of checks:

  Family A — manifest-INDEPENDENT (always strict):
    - file presence
    - is_clear flag ↔ content invariant
    - contiguous indices 1..110
    - canonical /clear hash uniqueness (all 35 /clear files byte-identical)
    - no accidental duplicates among non-clear prompts
    - total byte size cap (sanity)

  Family B — manifest-COMPARISON (strict, post DF-2/DF-3 fix):
    - sha256 match
    - byte_count + char_count match
"""

import hashlib
import json
from pathlib import Path

import pytest

pytestmark = pytest.mark.prompt_runner


def _manifest(forked_project: Path) -> list:
    return json.loads(
        (forked_project / "prompt-runner" / "manifest.json").read_text(encoding="utf-8")
    )


def _all_indices():
    return list(range(1, 111))


# ---------------------------------------------------------------------------
# Family A — manifest-independent regression (110 strict cases per check)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("idx", _all_indices())
def test_prompt_file_present(forked_project, idx):
    entries = _manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    assert p.exists(), f"prompt {idx} ({entry['file']}) missing"


@pytest.mark.parametrize("idx", _all_indices())
def test_clear_flag_invariant(forked_project, idx):
    entries = _manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    text = p.read_text(encoding="utf-8").strip()
    if entry["is_clear"]:
        assert text == "/clear"
    else:
        assert text != "/clear"


def test_indices_contiguous_1_to_110(forked_project):
    entries = _manifest(forked_project)
    indices = sorted(e["index"] for e in entries)
    assert indices == list(range(1, 111)), "indices not contiguous 1..110"


def test_clear_prompts_share_canonical_hash(forked_project):
    """All `/clear` prompts must be byte-identical (no whitespace drift)."""
    entries = _manifest(forked_project)
    actual_hashes = set()
    for e in entries:
        if e["is_clear"]:
            p = forked_project / "prompt-runner" / "prompts" / e["file"]
            actual_hashes.add(hashlib.sha256(p.read_bytes()).hexdigest())
    assert len(actual_hashes) == 1, (
        f"/clear prompts have {len(actual_hashes)} distinct hashes; expected 1"
    )


def test_non_clear_prompts_no_accidental_duplicates(forked_project):
    """Detects copy-paste errors among substantive prompts. Hashes computed
    from actual files (not manifest) so this is independent of the drift."""
    entries = _manifest(forked_project)
    seen = {}
    dupes = []
    for e in entries:
        if e["is_clear"]:
            continue
        p = forked_project / "prompt-runner" / "prompts" / e["file"]
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        if h in seen:
            dupes.append((seen[h], e["index"]))
        else:
            seen[h] = e["index"]
    assert not dupes, f"duplicate non-clear prompts: {dupes}"


def test_total_byte_size_under_cap(forked_project):
    total = 0
    for p in (forked_project / "prompt-runner" / "prompts").iterdir():
        total += p.stat().st_size
    assert total < 1 * 1024 * 1024, f"total prompt bytes = {total} > 1 MiB"


def test_clear_count_matches_manifest_flag(forked_project):
    """The flag distribution itself doesn't suffer from the byte drift —
    is_clear is metadata, not derived from the file body."""
    entries = _manifest(forked_project)
    flagged = sum(1 for e in entries if e["is_clear"])
    assert flagged == 35, f"is_clear count: {flagged} (expected 35)"


# ---------------------------------------------------------------------------
# Family B — manifest comparison (strict, post DF-2/DF-3 regen)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("idx", _all_indices())
def test_prompt_sha256_matches_manifest(forked_project, idx):
    entries = _manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    assert hashlib.sha256(p.read_bytes()).hexdigest() == entry["sha256"]


@pytest.mark.parametrize("idx", _all_indices())
def test_prompt_md5_matches_manifest(forked_project, idx):
    entries = _manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    assert hashlib.md5(p.read_bytes()).hexdigest() == entry["md5"]


@pytest.mark.parametrize("idx", _all_indices())
def test_prompt_byte_count_matches_manifest(forked_project, idx):
    entries = _manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    assert p.stat().st_size == entry["byte_count"]


@pytest.mark.parametrize("idx", _all_indices())
def test_prompt_char_count_matches_manifest(forked_project, idx):
    entries = _manifest(forked_project)
    entry = next(e for e in entries if e["index"] == idx)
    p = forked_project / "prompt-runner" / "prompts" / entry["file"]
    assert len(p.read_text(encoding="utf-8")) == entry["char_count"]


# ---------------------------------------------------------------------------
# Drift sentinel — replaces the prior xfail-fingerprint test. Asserts the
# manifest is *currently in sync* with all prompt files. Future drift trips
# this single test instead of a wall of xfailures.
# ---------------------------------------------------------------------------


def test_manifest_is_in_sync_with_all_prompts(forked_project):
    entries = _manifest(forked_project)
    drifts = []
    for e in entries:
        p = forked_project / "prompt-runner" / "prompts" / e["file"]
        raw = p.read_bytes()
        if hashlib.sha256(raw).hexdigest() != e["sha256"]:
            drifts.append(("sha256", e["file"]))
        if len(raw) != e["byte_count"]:
            drifts.append(("byte_count", e["file"]))
    assert not drifts, (
        f"manifest drift re-introduced: {drifts[:5]}{'...' if len(drifts) > 5 else ''}"
    )
