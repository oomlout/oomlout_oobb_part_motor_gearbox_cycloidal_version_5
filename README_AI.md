# Rebuilding V11

Run these commands from the repository root with the configured SolidCraft environment, Blender and Bambu Studio available.

1. Edit a [ratio definition](config/part_details/) or the [shared native master](version_11.solidcraft). Preserve the existing print numbers.
2. Run `python action_make_all.py` for a full rebuild. The populate and working_oomp stages create each full ID in parts_source and parts before export. The assembly stage publishes each numbered print and its guide.
3. Run `python working_print_projects.py --slice` to refresh the combined slice report.
4. Run `python -m pytest tests/test_version_11.py tests/test_release.py` and `python action_check_viewers.py`. After Pages deploys, run `python action_check_viewers.py --live`.

For documentation changes with verified geometry, use `python working.py --assembly-only`. The offline HTML embeds the booklet and inventory. Physical fit and load capacity require bench testing.
