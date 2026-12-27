# Rebuilding the 20:1 kit

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.yaml) · [Project workflow](../../README_AI.md)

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

[Layout SCAD](3dpr.scad) · [Layout STL](3dpr.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 48 indexed pieces](part_1/)
<!-- workshop:end -->

Edit the [ratio definition](../../config/part_details/oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction/working.yaml). Keep the printed numbers stable.

Compare the [materialised record](working.yaml) and [print list](pieces.json) with the [assembly manifest](assembly/assembly_manifest.json).

Review the [motion report](motion_verification.json), [assembly checks](assembly_verification.json) and [sliced plates](plates.yaml). CAD checks do not establish physical fit or load capacity.

See the [rebuild commands](../../README_AI.md).
