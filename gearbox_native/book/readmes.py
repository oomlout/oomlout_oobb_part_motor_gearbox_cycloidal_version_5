"""Build the project overview and the bench instructions from the booklet manifest."""
from pathlib import Path
from PIL import Image, ImageOps
from .geometry import ROOT

AI = ("This is an entirely AI-generated coding project. The source code is largely unreadable "
      "by humans, but usable generated files are included. It is published so others can "
      "use their own AI tools to understand, modify and regenerate the design.")
NOTICE = "> AI-generated CAD images and instructions. Errors possible."


def guide_links(book, identity, prefix=""):
    raw = book["project_url"].replace("github.com", "raw.githubusercontent.com")
    offline = f"{raw}/main/parts/{identity}/assembly/assembly_instructions.html"
    return (f"[Open assembly viewer]({book['viewer_url']}) · [Download offline guide (HTML)]({offline}) · "
            f"[Assembly booklet (PDF)]({prefix}assembly/assembly_instructions.pdf) · "
            f"[Inventory (CSV)]({prefix}assembly/parts.csv)")


def write(part, data):
    book = data["book"]
    path = part/"assembly"
    thumbs = path/"readme"
    thumbs.mkdir(exist_ok=True)
    with Image.open(path/"render/raw/book_cover.png") as image:
        canvas = Image.new("RGB",image.size,"#fffdf9")
        canvas.paste(image,mask=image.getchannel("A"))
        canvas.thumbnail((800,640))
        canvas.save(thumbs/"assembled.png")
        canvas.thumbnail((220,180))
        canvas.save(thumbs/"index.png")
    for step in data["steps"]:
        key = step["key"]
        with Image.open(path/"cards"/(key+".png")) as image:
            ImageOps.contain(image,(400,300)).save(thumbs/(key+".png"))
    viewer = book["viewer_url"]
    pdf = "assembly/assembly_instructions.pdf"
    ratio = int(data["parameters"]["ring_count"])
    eccentricity = data["parameters"]["eccentricity"]
    lines = [f"# Manual {ratio}:1 cycloidal gearbox", "", "## Summary", "", book["description"],
             "", NOTICE, "", guide_links(book, part.name), "", "![Assembled square-flange gearbox](assembly/readme/assembled.png)",
             "", "## Details", "",
             f"The two cycloids each have {ratio - 1} lobes and run on opposed cams with {eccentricity:g} mm eccentricity. "
             f"The turquoise casing carries {ratio} contacts. Fixing the casing instead gives a {ratio - 1}:1 output at the black carrier, opposite the input.",
             "", f"Print each plate of the [editable P1S kit](working.3mf) once. It contains {data['printed_piece_count']} printed pieces for the square-flange build, including {ratio} loose contact sleeves. "
             "The [print guide](PRINT_KIT.md) lists the plate colours and the alternative flanges and contact ring.",
             "", "[Editable SolidCraft preset](gearbox_controls.solidcraft) · [Shared source master](../../version_11.solidcraft) · [Assembled CAD](true.solidcraft) · [Exploded CAD](exploded.solidcraft) · "
             "[Full print layout](3dpr.scad) · [Individual STLs](native_parts/)",
             "", "Edit the shared master to change all gearboxes. Run `python action_make_all.py` to regenerate the populated ratios. "
             "Run `python working.py --assembly-only` to rebuild these instructions from the verified export.",
             "", "## 3D Print", "", "[Editable four-plate print kit](working.3mf) · [Plate description](plates.yaml) · [Print guide](PRINT_KIT.md). Print all four plates once: two turquoise, one black and one yellow. The combined collection is in [output/main](../../output/main/).",
             "", "## Parts", "", "[Nut-carrier colour key](assembly/nut_carriers.png) · [Nut-loading steps](assembly/nut_carrier_steps.png)",
             "", "[![Labelled exploded assembly](exploded_labeled.png)](exploded_labeled.png)",
             "", "Hardware for one square-flange gearbox with all mounting pockets populated. External frame, drive and load fasteners depend on the installation.",
             "", "| Hardware | Size or use | Quantity | OOMP code |", "| --- | --- | ---: | --- |"]
    uses = {"H1":"50 × 65 × 7 mm, one at each end", "H2":"20 × 27 × 4 mm, two shaft and two disc bearings",
            "H3":f"{ratio} casing contacts","H4":"Six guides and two shaft ties","H5":"Three per cycloid",
            "H6":f"{ratio} casing, 6 guides, 2 ties, 6 disc clamps and 24 mounting nuts"}
    for key,use in uses.items():
        p = data["parts"][key]
        lines.append(f"| [{p['name']}]({p['url']}) | {use} | {p['quantity']} | [{p['md5_6_alpha']}]({p['short_url']}) |")
    lines += ["", "### Numbered prints", "",
              "Each row represents one physical print. The part folder includes a preview, STL and a link to its native STEP file.", "",
              "| Print | Component | Plate | First step |", "| --- | --- | ---: | ---: |"]
    pieces = sorted((p for step in data["steps"] for p in step["pieces"]), key=lambda p: p["index"])
    for p in pieces:
        lines.append(f"| [P{p['index']}](part_{p['index']}/) | {p['name']} | {p['plate']} | {p['step']} |")
    lines += ["","[Complete printed and hardware inventory](assembly/parts.csv)", "", "## Assembly", "",
              f"[Open the assembly viewer]({viewer}) · [Download the landscape A4 booklet]({pdf})",
              "", "The viewer opens on the cover. "
              "Print the PDF at actual size, using booklet imposition only once if folding it.",
              "", "Prepare a 2.5 mm hex key for the socket caps and a 2 mm key for the countersunk screws. "
              "Lay out the A and B cam pairs separately. The drawings show the native upper end on the bench, with the shaft screws pointing up.", ""]
    for i,step in enumerate(data["steps"],1):
        k = step["key"]
        lines.extend([f"{i}. **{step['title']}.** {step['action']}", ""])
        if step["pieces"]:
            links = " · ".join(f"[P{p['index']}](part_{p['index']}/)" for p in step["pieces"])
            lines.extend([f"    Use {links}", ""])
        lines.extend([f"    [![Step {i}. {step['title']}](assembly/readme/{k}.png)](assembly/cards/{k}.png)", ""])
    lines.extend(["The assembly sequence and nut access have been checked in CAD. Physical fit and load capacity remain unverified.", ""])
    (part/"README.md").write_text("\n".join(lines),encoding="utf8", newline="\n")
    notes = [f"# Rebuilding the {ratio}:1 kit", "",
             f"Edit the [ratio definition](../../config/part_details/{part.name}/working.yaml). Keep the printed numbers stable.",
             "", "Compare the [materialised record](working.yaml) and [print list](pieces.json) with the [assembly manifest](assembly/assembly_manifest.json).",
             "", "Review the [motion report](motion_verification.json), [assembly checks](assembly_verification.json) and [sliced plates](plates.yaml). CAD checks do not establish physical fit or load capacity.",
             "", "See the [rebuild commands](../../README_AI.md).", ""]
    (part/"README_AI.md").write_text("\n".join(notes), encoding="utf8", newline="\n")


def write_index():
    from working_oomp_populate import build_oomp_id, get_options, define_assembly_book

    options = get_options()
    first = build_oomp_id(options[0])
    lines = [
        "# OOBB cycloidal gearbox", "",
        "Hold the black inner carrier fixed and drive the centre shaft. The ratio gives the number of input turns for one turn of the turquoise outer casing. Each ratio uses two opposed cycloids, square OOBB flanges and 6810 casing bearings.", "",
        AI, "", NOTICE, "",
        *(f"**{o['reduction']}:1** " + guide_links(define_assembly_book(o["reduction"]), build_oomp_id(o),
                                                f"parts/{build_oomp_id(o)}/") + "\n" for o in options),
        f"[![Assembled gearbox](parts/{first}/assembly/readme/assembled.png)](parts/{first}/README.md)", "",
        "## 3D Print", "",
        "The combined editable printer project is in [`output/main/`](output/main/). Each gearbox has its own editable 3MF in its part folder; print all four named plates for the chosen ratio.", "",
        "## Assembly", "",
        "| Reduction | CAD and code | Print kit | Build notes | Assembly viewer | Booklet | Hardware |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for option in options:
        ratio = option["reduction"]
        folder = "parts/" + build_oomp_id(option)
        viewer = define_assembly_book(ratio)["viewer_url"]
        lines.append(f"| **{ratio}:1** | [SolidCraft]({folder}/gearbox_controls.solidcraft) · [Ratio definition](config/part_details/{build_oomp_id(option)}/working.yaml) | "
                     f"[4-plate 3MF]({folder}/working.3mf) | [Illustrated guide]({folder}/README.md#assembly) | "
                     f"[Open viewer]({viewer}) | [PDF]({folder}/assembly/assembly_instructions.pdf) | [BOM]({folder}/assembly/parts.csv) |")
    lines += ["", "## Regenerate", "",
              "For a new reduction, run a command such as `python working_populate.py --new-ratio 24` and inspect the new [ratio definition](config/part_details/). "
              "Run `python action_make_all.py` from the repository root to build each editable preset, export and check its geometry, and regenerate its print kit, guide and table row. "
              "The [shared native master](version_11.solidcraft) contains the design. Above 20:1, eccentricity is 30 mm divided by the reduction so both presets can use the same casing diameter and sleeve size. The build checks the resulting profile, assembly paths and print plates.",
              "", "The [build entry point](action_make_all.py) uses the configured SolidCraft Python environment, Blender and Bambu Studio.", ""]
    (ROOT/"README.md").write_text("\n".join(lines), encoding="utf8", newline="\n")
    notes = ["# Rebuilding V11", "",
             "Run these commands from the repository root with the configured SolidCraft environment, Blender and Bambu Studio available.", "",
             "1. Edit a [ratio definition](config/part_details/) or the [shared native master](version_11.solidcraft). Preserve the existing print numbers.",
             "2. Run `python action_make_all.py` for a full rebuild. The populate and working_oomp stages create each full ID in parts_source and parts before export. The assembly stage publishes each numbered print and its guide.",
             "3. Run `python working_print_projects.py --slice` to refresh the combined slice report.",
             "4. Run `python -m pytest tests/test_version_11.py tests/test_release.py` and `python action_check_viewers.py`. After Pages deploys, run `python action_check_viewers.py --live`.",
             "", "For documentation changes with verified geometry, use `python working.py --assembly-only`. The offline HTML embeds the booklet and inventory. Physical fit and load capacity require bench testing.", ""]
    (ROOT/"README_AI.md").write_text("\n".join(notes), encoding="utf8", newline="\n")
    output = ROOT / "output/main"
    if (output / "working.3mf").is_file():
        text = ["# Cycloidal gearbox print collection", "", "[Open the combined editable 3MF](working.3mf). It contains four named plates per ratio; print all four plates for the gearbox you choose.", "", "| Ratio | Individual kit |", "| --- | --- |"]
        for option in options:
            folder = build_oomp_id(option)
            text.append(f"| {option['reduction']}:1 | [Four-plate kit](../../parts/{folder}/working.3mf) |")
        text += ["", "Plate colours: two turquoise, one black and one yellow per gearbox. See [plates.yaml](plates.yaml) for source files and plate details.", ""]
        (output / "README.md").write_text("\n".join(text), encoding="utf8", newline="\n")
