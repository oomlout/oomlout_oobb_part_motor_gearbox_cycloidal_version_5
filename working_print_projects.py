"""Build the combined and per-design editable P1S projects."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import tempfile
from zipfile import ZipFile

import trimesh
import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import slice_print_projects
from project_summary import SummaryPlate, publish_summary

from working_3mf import RECIPES, load_mesh, placements, read_recipe, slice_project
from working_oomp_populate import build_oomp_id, get_options

TITLE = "OOBB V11 cycloidal gearboxes"


def build_plates():
    for option in get_options():
        identity = build_oomp_id(option)
        part = ROOT / "parts" / identity
        recipe = read_recipe(part, RECIPES / "version_11.json")
        for spec in recipe["plates"]:
            sources = []
            pieces = []
            for group in spec["groups"]:
                for name, x, y in placements(group):
                    source = part / "native_parts" / (name + ".stl")
                    mesh, _ = load_mesh(source)
                    mesh.apply_translation((x, y, 0))
                    sources.append(source.relative_to(ROOT).as_posix())
                    pieces.append((name.replace("_", " "), mesh))
            yield SummaryPlate(
                identity, f"{recipe['title']} / {spec['name']}", pieces, sources,
                "Use the complete set of named plates for this gearbox.",
                filaments=[spec["filament"]] * len(pieces), keep_layout=True, center_layout=False,
            )


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    plates = [plate for plate in build_plates() if kwargs["filter"] in plate.part_id]
    if not plates:
        raise ValueError("No matching gearbox plates")
    indexes = []
    # Preserve the dedicated production kits and their validated machine settings.
    # Describe those existing kits rather than replacing them with summary projects.
    for part_id in dict.fromkeys(p.part_id for p in plates):
        folder = ROOT / "parts" / part_id
        kit = folder / "working.3mf"
        archive_hash = hashlib.sha256(kit.read_bytes()).hexdigest()
        validation = json.loads((folder / "P1S_VALIDATION.json").read_text(encoding="utf-8"))
        with ZipFile(kit) as archive:
            for name, expected in validation["sha256"].items():
                if hashlib.sha256(archive.read(name)).hexdigest() != expected:
                    raise ValueError(f"Production kit differs from its validation: {part_id} / {name}")
        selected = [p for p in plates if p.part_id == part_id]
        if len(selected) != len(validation["production_plates"]):
            raise ValueError(f"Production plate count differs: {part_id}")
        if kwargs["slice_profiles"]:
            with tempfile.TemporaryDirectory() as scratch:
                slice_project(kit, Path(scratch) / "slice")
            if hashlib.sha256(kit.read_bytes()).hexdigest() != archive_hash:
                raise ValueError(f"Production kit changed while slicing: {part_id}")
            validation = json.loads((folder / "P1S_VALIDATION.json").read_text(encoding="utf-8"))
        rows = []
        for number, plate in enumerate(selected, 1):
            rows.append(dict(plate=number, name=plate.name, source_stls=plate.source_stls,
                             source_sha256=[hashlib.sha256((ROOT / source).read_bytes()).hexdigest() for source in plate.source_stls],
                             printed_pieces=len(plate.pieces), filament_slots=sorted(set(plate.slots())),
                             notes=plate.notes))
        index = dict(project=part_id, source_paths_relative_to="repository root",
                     files=[dict(file="working.3mf", sha256=archive_hash, plates=rows)])
        previous_path = folder / "plates.yaml"
        previous = yaml.safe_load(previous_path.read_bytes()) if previous_path.is_file() else {}
        prior = (previous or {}).get("slice_validation", [])
        if kwargs["slice_profiles"]:
            checked = validation["production_plates"]
            for number, (plate, result) in enumerate(zip(selected, checked, strict=True), 1):
                if (result["plate"] != number or result["objects"] != len(plate.pieces)
                        or sorted(result["filament_slots"]) != sorted(set(plate.slots())) or result["warnings"]):
                    raise ValueError(f"Slice evidence does not match the production recipe: {part_id} plate {number}")
            index["slice_validation"] = [dict(file="working.3mf", sha256=archive_hash,
                                               slicer=validation["slicer"], plates=checked)]
        elif (len(prior) == 1 and prior[0].get("file") == "working.3mf" and prior[0].get("sha256") == archive_hash
              and len(prior[0].get("plates", [])) == len(rows)
              and all(p.get("plate") == number and p.get("objects") == len(plate.pieces)
                      and sorted(p.get("filament_slots", [])) == sorted(set(plate.slots())) and not p.get("warnings")
                      for number, (plate, p) in enumerate(zip(selected, prior[0]["plates"], strict=True), 1))):
            index["slice_validation"] = prior
        (folder / "plates.yaml").write_text(yaml.safe_dump(index, sort_keys=False, allow_unicode=True), encoding="utf-8")
    if not kwargs["filter"]:
        folder = ROOT / "output/main"
        publish_summary(plates=plates, template=ROOT / "source_file/print_profiles/default.3mf",
                        folder=folder, title=TITLE, repo_root=ROOT)
        indexes.append(folder / "plates.yaml")
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
