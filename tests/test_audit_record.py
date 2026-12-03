"""The cached audit names what it was built against, and goes stale when that moves.

`audit/latest.json` records the Mathlib and Tau Ceti revisions Lake resolved,
and its `sources_sha256` covers the Lean sources and the two version files, so
a version step with no rebuild leaves the cached audit stale. A record written
before these rules is refused, with the command that regenerates it.
"""

import json
import shutil
from pathlib import Path

import pytest

from mdept import ConfigError, audit

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def stage(tmp_path: Path) -> Path:
    root = tmp_path / "good_public"
    shutil.copytree(FIXTURES / "good_public", root, ignore=shutil.ignore_patterns("__pycache__"))
    return root


def test_tauceti_rev_is_read_from_the_manifest(tmp_path):
    root = stage(tmp_path)
    path = root / "lake-manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    for package in manifest["packages"]:
        if package["name"] == "TauCeti":
            package["rev"] = "abc123"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert audit.package_rev(root, audit.TAUCETI_PACKAGE) == "abc123"


@pytest.mark.parametrize("name, text", [
    ("lean-toolchain", "leanprover/lean4:v4.99.0\n"),
    ("lake-manifest.json", '{"packages": []}\n'),
])
def test_a_version_file_alone_changes_the_digest(tmp_path, name, text):
    root = stage(tmp_path)
    before = audit.sources_sha256(root)
    (root / name).write_text(text, encoding="utf-8")
    assert audit.sources_sha256(root) != before


@pytest.mark.parametrize("change", ["old schema_version", "no tauceti_rev"])
def test_an_old_record_is_refused(tmp_path, change):
    root = stage(tmp_path)
    path = root / audit.CACHED_AUDIT
    record = json.loads(path.read_text(encoding="utf-8"))
    if change == "old schema_version":
        record["schema_version"] = 2
    record.pop("tauceti_rev", None)
    path.write_text(json.dumps(record), encoding="utf-8")
    with pytest.raises(ConfigError) as raised:
        audit.read_cached_audit(root)
    assert "make lean" in str(raised.value)
