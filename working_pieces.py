"""Match every native print to a permanent kit number, plate and first use."""
from collections import Counter
from pathlib import Path
import json
import shutil
import zipfile

import trimesh
import yaml

from working_3mf import RECIPES, placements, read_recipe
from working_populate import definition
import working_printed_pieces as printed


def index_kit(**kwargs):
    folder = Path(kwargs["folder"])
    data = kwargs["data"]
    ratio = int(data["parameters"]["ring_count"])
    record = definition(ratio=ratio)
    if record["id"] != folder.name:
        raise ValueError(f"Wrong gearbox definition for {folder}")
    with zipfile.ZipFile(folder / "gearbox_controls.solidcraft") as archive:
        document = json.loads(archive.read("document.json"))
    expressions = {p["name"]: p["expr"] for p in document["params"]}
    if any(expressions.get(k) != v for k, v in record["native_parameters"].items()):
        raise ValueError(f"Rebuild the native preset for {folder.name} before generating the guide")
    for source in (folder, folder.parents[1] / "parts_source" / folder.name):
        material = yaml.safe_load((source / "working.yaml").read_bytes())
        for field in ("printed_pieces", "native_parameters"):
            if material[field] != record[field] or material["oobb_details"][field] != record[field]:
                raise ValueError(f"Repopulate {folder.name} before changing {field}")
    recipe = read_recipe(folder, RECIPES / "version_11.json")
    plates = {}
    for number, plate in enumerate(recipe["plates"], 1):
        for group in plate["groups"]:
            for body, _, _ in placements(group):
                if body in plates:
                    raise ValueError(f"Repeated body on print plate {body}")
                plates[body] = number
    steps = {}
    for number, step in enumerate(data["steps"], 1):
        step["pieces"] = []
        for name in step["add"]:
            if name in plates:
                if name in steps:
                    raise ValueError(f"Repeated assembly step for {name}")
                steps[name] = number
    specs = []
    bodies = sorted(record["printed_pieces"], key=lambda item: item["index"])
    if set(plates) != set(steps) or set(steps) != {p["body"] for p in bodies}:
        raise ValueError("Definition, assembly and native print kit do not match")
    for item in bodies:
        body = item["body"]
        if plates[body] != item["plate"] or steps[body] != item["step"]:
            raise ValueError(f"Check plate and assembly step for {body}")
        key = body.split(" (")[0]
        part = data["parts"][key]
        label = part["name"]
        if part["quantity"] > 1:
            copy = int(body.split(" (")[1][:-1]) if " (" in body else 1
            label += f" ({copy}/{part['quantity']})"
        specs.append(dict(index=item["index"], role=item["role"], name=label, plate=item["plate"]))
    rows = printed.describe(folder, specs)
    data["book"]["holder_url"] = data["book"]["project_url"] + "/tree/main/parts/" + folder.name
    for row, item in zip(rows, bodies, strict=True):
        body = item["body"]
        key = body.split(" (")[0]
        source = folder / "native_parts" / (body + ".stl")
        step_source = source.with_suffix(".step")
        mesh = trimesh.load_mesh(source)
        if not mesh.is_volume or mesh.body_count != 1 or abs(mesh.bounds[0, 2]) > .01:
            raise ValueError(f"Expected a single closed print on the bed for {body}")
        leaf = folder / row["folder"]
        leaf.mkdir(exist_ok=True)
        shutil.copyfile(source, leaf / "3dpr.stl")
        shutil.copyfile(folder / "assembly/render/raw" / f"part_{key}.png", leaf / "3dpr.png")
        (leaf / "3dpr.scad").write_text('import("3dpr.stl", convexity=10);\n', encoding="utf-8", newline="\n")
        row.update(body=body, bom_key=key, step=item["step"], source=source.relative_to(folder).as_posix(),
                   source_sha256=printed.digest(source), step_sha256=printed.digest(step_source),
                   stl_sha256=printed.digest(leaf / "3dpr.stl"))
        if row["source_sha256"] != row["stl_sha256"]:
            raise ValueError(f"Changed printable mesh {body}")
        (leaf / "piece.yaml").write_text(yaml.safe_dump(row, sort_keys=False, allow_unicode=True),
                                         encoding="utf-8", newline="\n")
        ref = printed.book_part(row, data["book"]["project_url"])
        ref.update(body=body, plate=item["plate"], step=item["step"], key=key)
        data["parts"][key].setdefault("pieces", []).append(ref)
        data["steps"][item["step"] - 1]["pieces"].append(ref)
    for step in data["steps"]:
        expected = {k: n for k, n in step["loose_parts"].items() if k in data["printed_keys"]}
        if Counter(piece["key"] for piece in step["pieces"]) != expected:
            raise ValueError(f"Wrong print quantities at {step['key']}")
    printed.write_exports(folder, rows)
    top = folder.parents[1]
    sources = ["working_assembly.py", "working_oomp_populate.py", "working_populate.py",
               "working_printed_pieces.py", "working_pieces.py", "working_3mf.py",
               "source_file/print_kit/version_11.json", "gearbox_native/book/booklet.py",
               "gearbox_native/book/assembly_book_sheets.py", "presentation/scripts/assembly_offline.py",
               "gearbox_native/book/viewer.py", "gearbox_native/book/assembly_viewer.html",
               "gearbox_native/book/readmes.py", "oomp_labels.py", "bip_39_wordlist.txt",
               f"config/part_details/{folder.name}/working.yaml"]
    for name in ("pieces.json", "native_export_verification.json", "working.yaml", "assembly_verification.json",
                 "P1S_VALIDATION.json", "working.3mf", "true.step", "3dpr.stl"):
        sources.append(f"parts/{folder.name}/{name}")
    data["source_hashes"] = {name: source_hash(top / name) for name in sources}


def source_hash(path):
    import hashlib
    content = path.read_bytes()
    if path.suffix in (".py", ".yaml", ".json", ".html") and "parts" not in path.parts:
        content = content.replace(b"\r\n", b"\n")
    return hashlib.sha256(content).hexdigest()
