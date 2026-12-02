# Gearbox assembly documentation

Choose a reduction in the [gearbox table](../README.md). Each row opens the matching illustrated build notes, online viewer, PDF and hardware inventory.

Edit the [populate definition](../working_oomp_populate.py) to change the assembly recipe. Run `python working.py --assembly-only` to rebuild the instructions from the verified CAD exports.

The PDF and offline viewer share the same landscape A4 pages. Page 3, **Parts**, shows the printed inventory and linked OOMP hardware for the selected ratio. The viewer opens on the cover, and page 4 shows steps 1–4. After the finished assembly, the signature padding provides a ruled **Build notes** sheet and a 5 mm dot-grid **Sketches** sheet. The booklet uses local copies of the shared OOBB [page plan](../gearbox_native/book/assembly_book_pages.py) and [sheet layouts](../gearbox_native/book/assembly_book_sheets.py).
