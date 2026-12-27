# OOBB cycloidal gearbox

<!-- workshop:start -->
Choose a 20∶1 or 30∶1 reduction. Hold the inner carrier fixed and turn the input shaft to move the outer casing.

[Example design](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/) · [Print project](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.3mf) · [Print layout](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/3dpr.stl) · [Offline guide](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/assembly_instructions.html) · [Assembly PDF](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/assembly_instructions.pdf) · [Browse sizes](navigation_oobb/)

[![a cycloidal reduction stage](showcase/in-use.jpg)](showcase/workshop.blend)

*A drive pedestal under the square gearbox shows the central input and the clearance around the rotating flanges. The pedestal illustrates the drive arrangement.* [Open the Blender scene](showcase/workshop.blend) · [Rebuild this example](README_AI.md)

**Before you print** — Check the ratio on the native design. Do not mix the cycloids, carriers or indexed print files from the two sets.

[OOBB system](https://github.com/oomlout/oomlout_oobb_version_5) · [OOMP hardware sources](showcase/SOURCES.md) · AI-generated CAD illustration. Check physical fit before use.
<!-- workshop:end -->

Hold the black inner carrier fixed and drive the centre shaft. The ratio gives the number of input turns for one turn of the turquoise outer casing. Each ratio uses two opposed cycloids, square OOBB flanges and 6810 casing bearings.

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

> AI-generated CAD images and instructions. Errors possible.

**20:1** [Open assembly viewer](https://oomlout.github.io/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/20-to-1/) · [Download offline guide (HTML)](https://raw.githubusercontent.com/oomlout/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/main/parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/assembly_instructions.html) · [Assembly booklet (PDF)](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/assembly_instructions.pdf) · [Inventory (CSV)](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/parts.csv)

**30:1** [Open assembly viewer](https://oomlout.github.io/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/30-to-1/) · [Download offline guide (HTML)](https://raw.githubusercontent.com/oomlout/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/main/parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/assembly/assembly_instructions.html) · [Assembly booklet (PDF)](parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/assembly/assembly_instructions.pdf) · [Inventory (CSV)](parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/assembly/parts.csv)

[![Assembled gearbox](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/readme/assembled.png)](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/README.md)

## 3D Print

The combined editable printer project is in [`output/main/`](output/main/). Each gearbox has its own editable 3MF in its part folder; print all four named plates for the chosen ratio.

## Assembly

| Reduction | CAD and code | Print kit | Build notes | Assembly viewer | Booklet | Hardware |
| --- | --- | --- | --- | --- | --- | --- |
| **20:1** | [SolidCraft](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/gearbox_controls.solidcraft) · [Ratio definition](config/part_details/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.yaml) | [4-plate 3MF](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.3mf) | [Illustrated guide](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/README.md#assembly) | [Open viewer](https://oomlout.github.io/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/20-to-1/) | [PDF](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/assembly_instructions.pdf) | [BOM](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/parts.csv) |
| **30:1** | [SolidCraft](parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/gearbox_controls.solidcraft) · [Ratio definition](config/part_details/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/working.yaml) | [4-plate 3MF](parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/working.3mf) | [Illustrated guide](parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/README.md#assembly) | [Open viewer](https://oomlout.github.io/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/30-to-1/) | [PDF](parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/assembly/assembly_instructions.pdf) | [BOM](parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/assembly/parts.csv) |

## Regenerate

For a new reduction, run a command such as `python working_populate.py --new-ratio 24` and inspect the new [ratio definition](config/part_details/). Run `python action_make_all.py` from the repository root to build each editable preset, export and check its geometry, and regenerate its print kit, guide and table row. The [shared native master](version_11.solidcraft) contains the design. Above 20:1, eccentricity is 30 mm divided by the reduction so both presets can use the same casing diameter and sleeve size. The build checks the resulting profile, assembly paths and print plates.

The [build entry point](action_make_all.py) uses the configured SolidCraft Python environment, Blender and Bambu Studio.
