"""Check the published V11 kits without launching SolidCraft or a slicer."""
import csv
import json
import re
from pathlib import Path
from urllib.parse import unquote

import fitz
import pytest
import yaml

import working_populate
from working_pieces import source_hash
from working_printed_pieces import digest

ROOT = working_populate.ROOT


def test_regenerate_catalogue(tmp_path, monkeypatch):
    import working_oomp
    monkeypatch.chdir(tmp_path)
    working_populate.main()
    for ratio in working_populate.ratios():
        identity = working_populate.definition(ratio=ratio)["id"]
        working_oomp.main(part_filter=identity)
        for directory in ("parts_source", "parts"):
            path = Path(directory) / identity / "working.yaml"
            def load_record(base):
                record = yaml.safe_load((base / path).read_bytes())
                # The label helper resolves existing templates relative to the checkout.
                for action in record.get("oomlout_ai_roboclick_1", {}).get("actions", []):
                    if "file_template" in action:
                        template = action["file_template"].replace("\\", "/")
                        suffix = "source_file/" + template.split("source_file/", 1)[1]
                        assert (ROOT / suffix).is_file()
                        action["file_template"] = suffix
                return record
            assert load_record(tmp_path) == load_record(ROOT)


@pytest.mark.parametrize("ratio", working_populate.ratios())
def test_print_links(ratio):
    definition = working_populate.definition(ratio=ratio)
    folder = ROOT / "parts" / definition["id"]
    nav = ROOT / "navigation_oobb/oobb/part/motor_gearbox/cycloidal/version_11" / f"{ratio}_to_1_reduction"
    assert (nav / "oomp_id.txt").read_text().strip() == folder.name
    assert digest(nav / "3dpr.stl") == digest(folder / "3dpr.stl")
    assembly = folder / "assembly"
    manifest = json.loads((assembly / "assembly_manifest.json").read_bytes())
    for name, sha in manifest["source_hashes"].items():
        assert source_hash(ROOT / name) == sha, name
    rows = json.loads((folder / "pieces.json").read_bytes())
    with (assembly / "parts.csv").open(encoding="utf-8-sig", newline="") as file:
        inventory = list(csv.DictReader(file))
    assert len(rows) == manifest["printed_piece_count"] == ratio + 28
    assert len(inventory) == len(rows) + 6
    assert sum(int(p["quantity"]) for p in inventory) == manifest["physical_item_count"]
    printed = {int(p["index"]): p for p in inventory if p["index"]}
    assert len(printed) == len(rows)
    with fitz.open(assembly / "assembly_instructions.pdf") as pdf:
        urls = [{link.get("uri") for link in page.get_links()} for page in pdf]
    assert len(urls) == 12
    assert urls[9] == {p["identity_source"] for p in printed.values()}
    for i, row in enumerate(rows, 1):
        assert row["index"] == i
        leaf = folder / f"part_{i}"
        assert yaml.safe_load((leaf / "piece.yaml").read_bytes()) == row
        assert digest(leaf / "3dpr.stl") == digest(folder / row["source"]) == row["stl_sha256"]
        assert digest((folder / row["source"]).with_suffix(".step")) == row["step_sha256"]
        record = printed[i]
        assert record["id"] == f"{folder.name}/part_{i}"
        assert record["quantity"] == "1"
        for key in ("plate", "step", "body"):
            assert str(row[key]) == record[key]
        step = row["step"] - 1
        assert record["identity_source"].endswith("/" + record["id"])
        assert record["identity_source"] in urls[3 + step // 4]
        assert record["id"] in {p["id"] for p in manifest["steps"][step]["pieces"]}


def test_combined_plates():
    folder = ROOT / "output/main"
    summary = yaml.safe_load((folder / "plates.yaml").read_bytes())
    assert summary["total_plates"] == 4 * len(working_populate.ratios())
    for project, check in zip(summary["files"], summary["slice_validation"], strict=True):
        assert digest(folder / project["file"]) == project["sha256"] == check["sha256"]
        for plate, result in zip(project["plates"], check["plates"], strict=True):
            assert plate["plate"] == result["plate"]
            assert plate["printed_pieces"] == result["objects"]
            assert not result["warnings"] and not result["filament_changes"]
            for path, sha in zip(plate["source_stls"], plate["source_sha256"], strict=True):
                assert digest(ROOT / path) == sha


def test_document_links():
    docs = [ROOT / "README.md", ROOT / "README_AI.md", ROOT / "output/main/README.md"]
    docs.extend((ROOT / "parts").rglob("README*.md"))
    for doc in docs:
        for link in re.findall(r'(?:\]\(|(?:src|href)=")([^)"]+)', doc.read_text(encoding="utf-8")):
            if not link.startswith(("http://", "https://")):
                assert (doc.parent / unquote(link.split("#")[0])).exists(), (doc, link)
