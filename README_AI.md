# Rebuilding V11

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/README.md) · [Part notes](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/README_AI.md) · [Edit inputs](config/part_details/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.yaml) · [Resolved record](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.yaml) · [Populated record](parts_source/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.yaml)

Full ID `oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction`

Input | Value
---|---
`reduction` | `20`
`native_parameters.reduction` | `20`

From the repository root use Python and the configured SolidCraft helper. The SCAD wrappers import existing STL files. Recreate the model from its native design.

```python
from pathlib import Path
import subprocess
import shutil
part = Path("parts") / "oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
import sys
from uuid import uuid4
design = part / "gearbox_controls.solidcraft"
subprocess.run([sys.executable, "action_export_native.py", "--design", str(design),
                "--output", str(output / uuid4().hex)], check=True)
```

Keep the reduction in the native master and input YAML aligned. The two ratios share the version 11 recipe. The native export above runs only this ratio.

**Check the result** — Compare the ratio in native_parameters with the motion verification. Keep the cycloids opposed and check bearing and shaft clearance at each stage. Check the ratio on the native design. Do not mix the cycloids, carriers or indexed print files from the two sets.

[Layout SCAD](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/3dpr.scad) · [Layout STL](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/3dpr.stl) · [Printer project](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.3mf) · [Plate assignments](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/plates.yaml) · [Assembly PDF](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/assembly/assembly_instructions.pdf) · [First of 48 indexed pieces](parts/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Run these commands from the repository root with the configured SolidCraft environment, Blender and Bambu Studio available.

1. Edit a [ratio definition](config/part_details/) or the [shared native master](version_11.solidcraft). Preserve the existing print numbers.
2. Run `python action_make_all.py` for a full rebuild. The populate and working_oomp stages create each full ID in parts_source and parts before export. The assembly stage publishes each numbered print and its guide.
3. Run `python working_print_projects.py --slice` to refresh the combined slice report.
4. Run `python -m pytest tests/test_version_11.py tests/test_release.py` and `python action_check_viewers.py`. After Pages deploys, run `python action_check_viewers.py --live`.

For documentation changes with verified geometry, use `python working.py --assembly-only`. The offline HTML embeds the booklet and inventory. Physical fit and load capacity require bench testing.
