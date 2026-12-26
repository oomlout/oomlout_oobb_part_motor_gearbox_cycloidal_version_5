"""Permanent kit numbers and exposed native parameters for V11 reductions."""
from collections import Counter
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent
DIRECTORY = ROOT / "config/part_details"
PREFIX = "oobb_part_motor_gearbox_cycloidal_version_11_"


def definition(**kwargs):
    ratio = kwargs["ratio"]
    directory = Path(kwargs.get("directory", DIRECTORY))
    identity = f"{PREFIX}{ratio}_to_1_reduction"
    path = directory / identity / "working.yaml"
    record = yaml.safe_load(path.read_bytes())
    if (record["id"] != identity or record["reduction"] != ratio or
            record["native_parameters"]["reduction"] != str(ratio)):
        raise ValueError(f"Reduction does not match its native preset or folder in {path}")
    pieces = record["printed_pieces"]
    if sorted(p["index"] for p in pieces) != list(range(1, ratio + 29)):
        raise ValueError(f"Expected {ratio + 28} numbered prints for {identity}")
    for field in ("body", "role"):
        if len({p[field] for p in pieces}) != len(pieces):
            raise ValueError(f"Duplicate {field} in {path}")
    counts = Counter(p["body"].split(" (")[0] for p in pieces)
    if counts["printed_contact_sleeve"] != ratio or counts["printed_drive_sleeve"] != 6:
        raise ValueError(f"Wrong sleeve quantities in {path}")
    return record


def ratios(**kwargs):
    directory = Path(kwargs.get("directory", DIRECTORY))
    values = []
    for path in directory.glob("*/working.yaml"):
        ratio = yaml.safe_load(path.read_bytes())["reduction"]
        if type(ratio) is not int or ratio < 3 or ratio in values:
            raise ValueError(f"Expected a unique integer reduction of at least 3 in {path}")
        if definition(ratio=ratio, directory=directory)["id"] != path.parent.name:
            raise ValueError(path)
        values.append(ratio)
    if not values:
        raise ValueError("No V11 ratio definitions")
    return tuple(sorted(values))


def main(**kwargs):
    from working_oomp_populate import main as populate
    return populate(**kwargs)



def new_definition(**kwargs):
    """Create an unbuilt V11 preset with the same journal, cam and drive numbering."""
    ratio = kwargs["ratio"]
    directory = Path(kwargs.get("directory", DIRECTORY))
    if type(ratio) is not int or ratio < 3:
        raise ValueError("Expected an integer reduction of at least three")
    base = definition(ratio=20, directory=directory)
    body = "printed_contact_sleeve"
    pieces = []
    for entry in base["printed_pieces"]:
        if not entry["body"].startswith(body):
            pieces.append(dict(entry))
    for copy in range(1, ratio + 1):
        pieces.append(dict(index=28 + copy, role=body if copy == 1 else f"{body}_{copy}",
                           body=body if copy == 1 else f"{body} ({copy})", plate=4, step=7))
    native = dict(reduction=str(ratio))
    if ratio > 20:
        native["eccentricity"] = "30 mm / reduction"
    return dict(id=f"{PREFIX}{ratio}_to_1_reduction", reduction=ratio,
                native_parameters=native, printed_pieces=pieces)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--new-ratio", type=int)
    ratio = parser.parse_args().new_ratio
    if ratio is None:
        main()
    else:
        entry = new_definition(ratio=ratio)
        folder = DIRECTORY / entry["id"]
        folder.mkdir(exist_ok=False)
        (folder / "working.yaml").write_text(yaml.safe_dump(entry, sort_keys=False), encoding="utf-8", newline="\n")
