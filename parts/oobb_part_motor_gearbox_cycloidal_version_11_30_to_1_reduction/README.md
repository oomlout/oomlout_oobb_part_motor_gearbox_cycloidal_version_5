# Manual 30:1 cycloidal gearbox

<!-- workshop:start -->
[Open assembly guide](https://oomlout.github.io/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/30-to-1/) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Print project](working.3mf) · [Print layout](3dpr.stl)

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

## Summary

A 3D-printable cycloidal gearbox for OOBB mechanisms. Drive the centre shaft and hold the inner carrier fixed to turn the outer casing once per 30 input turns.

> AI-generated CAD images and instructions. Errors possible.

[Open assembly viewer](https://oomlout.github.io/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/30-to-1/) · [Download offline guide (HTML)](https://raw.githubusercontent.com/oomlout/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/main/parts/oobb_part_motor_gearbox_cycloidal_version_11_30_to_1_reduction/assembly/assembly_instructions.html) · [Assembly booklet (PDF)](assembly/assembly_instructions.pdf) · [Inventory (CSV)](assembly/parts.csv)

![Assembled square-flange gearbox](assembly/readme/assembled.png)

## Details

The two cycloids each have 29 lobes and run on opposed cams with 1 mm eccentricity. The turquoise casing carries 30 contacts. Fixing the casing instead gives a 29:1 output at the black carrier, opposite the input.

Print each plate of the [editable P1S kit](working.3mf) once. It contains 58 printed pieces for the square-flange build, including 30 loose contact sleeves. The [print guide](PRINT_KIT.md) lists the plate colours and the alternative flanges and contact ring.

[Editable SolidCraft preset](gearbox_controls.solidcraft) · [Shared source master](../../version_11.solidcraft) · [Assembled CAD](true.solidcraft) · [Exploded CAD](exploded.solidcraft) · [Full print layout](3dpr.scad) · [Individual STLs](native_parts/)

Edit the shared master to change all gearboxes. Run `python action_make_all.py` to regenerate the populated ratios. Run `python working.py --assembly-only` to rebuild these instructions from the verified export.

## 3D Print

[Editable four-plate print kit](working.3mf) · [Plate description](plates.yaml) · [Print guide](PRINT_KIT.md). Print all four plates once: two turquoise, one black and one yellow. The combined collection is in [output/main](../../output/main/).

## Parts

[Nut-carrier colour key](assembly/nut_carriers.png) · [Nut-loading steps](assembly/nut_carrier_steps.png)

[![Labelled exploded assembly](exploded_labeled.png)](exploded_labeled.png)

Hardware for one square-flange gearbox with all mounting pockets populated. External frame, drive and load fasteners depend on the installation.

| Hardware | Size or use | Quantity | OOMP code |
| --- | --- | ---: | --- |
| [6810 bearing](https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/hardware_bearing_6800_series_6810_size_50_mm_id_65_mm_od_7_mm_depth) | 50 × 65 × 7 mm, one at each end | 2 | [7xku1](https://oom.lt/a/7xku1) |
| [6704 bearing](https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/hardware_bearing_6700_series_6704_size_20_mm_id_27_mm_od_4_mm_depth) | 20 × 27 × 4 mm, two shaft and two disc bearings | 4 | [4y780](https://oom.lt/a/4y780) |
| [M3 x 30 socket-cap screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_socket_cap_hex_head_black_m3_diameter_30_mm_length) | 30 casing contacts | 30 | [4x6wf](https://oom.lt/a/4x6wf) |
| [M3 x 35 socket-cap screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_socket_cap_hex_head_black_m3_diameter_35_mm_length) | Six guides and two shaft ties | 8 | [22vya](https://oom.lt/a/22vya) |
| [M3 x 6 countersunk screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_6_mm_length) | Three per cycloid | 6 | [61zh8](https://oom.lt/a/61zh8) |
| [M3 hex nut](https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/hardware_nut_m3) | 30 casing, 6 guides, 2 ties, 6 disc clamps and 24 mounting nuts | 68 | [3vb5b](https://oom.lt/a/3vb5b) |

### Numbered prints

Each row represents one physical print. The part folder includes a preview, STL and a link to its native STEP file.

| Print | Component | Plate | First step |
| --- | --- | ---: | ---: |
| [P1](part_1/) | Starting bearing cylinder | 1 | 1 |
| [P2](part_2/) | Starting carrier cap | 3 | 1 |
| [P3](part_3/) | Starting E journal | 4 | 1 |
| [P4](part_4/) | Starting OOBB plate | 1 | 4 |
| [P5](part_5/) | Carrier nut tray | 2 | 4 |
| [P6](part_6/) | Shaft nut tray | 3 | 4 |
| [P7](part_7/) | Starting carrier core | 4 | 6 |
| [P8](part_8/) | Starting N nut carrier | 4 | 6 |
| [P9](part_9/) | B outer C half | 3 | 8 |
| [P10](part_10/) | Disc B screw half | 2 | 9 |
| [P11](part_11/) | Disc B nut half | 2 | 9 |
| [P12](part_12/) | B inner C half | 3 | 11 |
| [P13](part_13/) | A inner C half | 3 | 11 |
| [P14](part_14/) | Disc A nut half | 2 | 12 |
| [P15](part_15/) | Disc A screw half | 2 | 12 |
| [P16](part_16/) | A outer C half | 3 | 14 |
| [P17](part_17/) | Finishing OOBB plate | 1 | 15 |
| [P18](part_18/) | Finishing carrier core | 3 | 15 |
| [P19](part_19/) | Finishing N nut carrier | 2 | 15 |
| [P20](part_20/) | Finishing bearing cylinder | 1 | 18 |
| [P21](part_21/) | Finishing carrier cap | 3 | 18 |
| [P22](part_22/) | Finishing E journal | 4 | 18 |
| [P23](part_23/) | Guide sleeve 7 × 16 mm (1/6) | 4 | 7 |
| [P24](part_24/) | Guide sleeve 7 × 16 mm (2/6) | 4 | 7 |
| [P25](part_25/) | Guide sleeve 7 × 16 mm (3/6) | 4 | 7 |
| [P26](part_26/) | Guide sleeve 7 × 16 mm (4/6) | 4 | 7 |
| [P27](part_27/) | Guide sleeve 7 × 16 mm (5/6) | 4 | 7 |
| [P28](part_28/) | Guide sleeve 7 × 16 mm (6/6) | 4 | 7 |
| [P29](part_29/) | Contact sleeve 7 × 16 mm (1/30) | 4 | 7 |
| [P30](part_30/) | Contact sleeve 7 × 16 mm (2/30) | 4 | 7 |
| [P31](part_31/) | Contact sleeve 7 × 16 mm (3/30) | 4 | 7 |
| [P32](part_32/) | Contact sleeve 7 × 16 mm (4/30) | 4 | 7 |
| [P33](part_33/) | Contact sleeve 7 × 16 mm (5/30) | 4 | 7 |
| [P34](part_34/) | Contact sleeve 7 × 16 mm (6/30) | 4 | 7 |
| [P35](part_35/) | Contact sleeve 7 × 16 mm (7/30) | 4 | 7 |
| [P36](part_36/) | Contact sleeve 7 × 16 mm (8/30) | 4 | 7 |
| [P37](part_37/) | Contact sleeve 7 × 16 mm (9/30) | 4 | 7 |
| [P38](part_38/) | Contact sleeve 7 × 16 mm (10/30) | 4 | 7 |
| [P39](part_39/) | Contact sleeve 7 × 16 mm (11/30) | 4 | 7 |
| [P40](part_40/) | Contact sleeve 7 × 16 mm (12/30) | 4 | 7 |
| [P41](part_41/) | Contact sleeve 7 × 16 mm (13/30) | 4 | 7 |
| [P42](part_42/) | Contact sleeve 7 × 16 mm (14/30) | 4 | 7 |
| [P43](part_43/) | Contact sleeve 7 × 16 mm (15/30) | 4 | 7 |
| [P44](part_44/) | Contact sleeve 7 × 16 mm (16/30) | 4 | 7 |
| [P45](part_45/) | Contact sleeve 7 × 16 mm (17/30) | 4 | 7 |
| [P46](part_46/) | Contact sleeve 7 × 16 mm (18/30) | 4 | 7 |
| [P47](part_47/) | Contact sleeve 7 × 16 mm (19/30) | 4 | 7 |
| [P48](part_48/) | Contact sleeve 7 × 16 mm (20/30) | 4 | 7 |
| [P49](part_49/) | Contact sleeve 7 × 16 mm (21/30) | 4 | 7 |
| [P50](part_50/) | Contact sleeve 7 × 16 mm (22/30) | 4 | 7 |
| [P51](part_51/) | Contact sleeve 7 × 16 mm (23/30) | 4 | 7 |
| [P52](part_52/) | Contact sleeve 7 × 16 mm (24/30) | 4 | 7 |
| [P53](part_53/) | Contact sleeve 7 × 16 mm (25/30) | 4 | 7 |
| [P54](part_54/) | Contact sleeve 7 × 16 mm (26/30) | 4 | 7 |
| [P55](part_55/) | Contact sleeve 7 × 16 mm (27/30) | 4 | 7 |
| [P56](part_56/) | Contact sleeve 7 × 16 mm (28/30) | 4 | 7 |
| [P57](part_57/) | Contact sleeve 7 × 16 mm (29/30) | 4 | 7 |
| [P58](part_58/) | Contact sleeve 7 × 16 mm (30/30) | 4 | 7 |

[Complete printed and hardware inventory](assembly/parts.csv)

## Assembly

[Open the assembly viewer](https://oomlout.github.io/oomlout_oobb_part_motor_gearbox_cycloidal_version_5/30-to-1/) · [Download the landscape A4 booklet](assembly/assembly_instructions.pdf)

The viewer opens on the cover. Print the PDF at actual size, using booklet imposition only once if folding it.

Prepare a 2.5 mm hex key for the socket caps and a 2 mm key for the countersunk screws. Lay out the A and B cam pairs separately. The drawings show the native upper end on the bench, with the shaft screws pointing up.

1. **Set down the socket end.** Place the socket-side cylinder, black carrier cap and yellow two-socket journal flange-down on a support with access underneath. The native model calls this end “upper”.

    Use [P1](part_1/) · [P2](part_2/) · [P3](part_3/)

    [![Step 1. Set down the socket end](assembly/readme/step_01.png)](assembly/cards/step_01.png)

2. **Stand all 38 screws.** Insert 30 M3 × 30 socket caps through the outer ring, six M3 × 35 through the carrier and two M3 × 35 through the yellow journal. Both shaft screw heads sit at this end. Support the heads while building upward.

    [![Step 2. Stand all 38 screws](assembly/readme/step_02.png)](assembly/cards/step_02.png)

3. **Seat the first two bearings.** Lower the 6810 over the black journal and the centred 6704 over the yellow journal. Seat both flat on their shoulders.

    [![Step 3. Seat the first two bearings](assembly/readme/step_03.png)](assembly/cards/step_03.png)

4. **Place the empty nut trays.** Lower the square socket-side plate. Slide the large teal eight-pocket 6810 tray and small black four-pocket shaft tray over the standing screws, with both sets of pockets open upward.

    Use [P4](part_4/) · [P5](part_5/) · [P6](part_6/)

    [![Step 4. Place the empty nut trays](assembly/readme/step_04.png)](assembly/cards/step_04.png)

5. **Load the twelve mounting nuts.** Drop eight M3 nuts into the teal tray and four into the black tray. Seat the flats in their pockets while the screw heads remain supported.

    [![Step 5. Load the twelve mounting nuts](assembly/readme/step_05.png)](assembly/cards/step_05.png)

6. **Close both trays.** Lower the large yellow 6810 carrier core onto the teal tray and the small yellow shaft nut carrier onto the black tray. Both covers should settle flat.

    Use [P7](part_7/) · [P8](part_8/)

    [![Step 6. Close both trays](assembly/readme/step_06.png)](assembly/cards/step_06.png)

7. **Add the sleeves.** Slide 30 yellow contact sleeves onto the ring screws and six yellow guide sleeves onto the inner screws. Seat the six guides in the carrier sockets.

    Use [P23](part_23/) · [P24](part_24/) · [P25](part_25/) · [P26](part_26/) · [P27](part_27/) · [P28](part_28/) · [P29](part_29/) · [P30](part_30/) · [P31](part_31/) · [P32](part_32/) · [P33](part_33/) · [P34](part_34/) · [P35](part_35/) · [P36](part_36/) · [P37](part_37/) · [P38](part_38/) · [P39](part_39/) · [P40](part_40/) · [P41](part_41/) · [P42](part_42/) · [P43](part_43/) · [P44](part_44/) · [P45](part_45/) · [P46](part_46/) · [P47](part_47/) · [P48](part_48/) · [P49](part_49/) · [P50](part_50/) · [P51](part_51/) · [P52](part_52/) · [P53](part_53/) · [P54](part_54/) · [P55](part_55/) · [P56](part_56/) · [P57](part_57/) · [P58](part_58/)

    [![Step 7. Add the sleeves](assembly/readme/step_07.png)](assembly/cards/step_07.png)

8. **Start cam B.** Slide the B outer cam onto the two shaft screws with its narrow eccentric journal facing up.

    Use [P9](part_9/)

    [![Step 8. Start cam B](assembly/readme/step_08.png)](assembly/cards/step_08.png)

9. **Prepare disc B.** On the bench, seat one 6704 between the B screw half and the B nut half. Match the three clamp holes before closing the halves.

    Use [P10](part_10/) · [P11](part_11/)

    [![Step 9. Prepare disc B](assembly/readme/step_09.png)](assembly/cards/step_09.png)

10. **Clamp disc B.** Fit three M3 nuts and three M3 × 6 countersunk screws. Seat the heads flush. Orient the closed disc with the screw heads facing down for installation.

    [![Step 10. Clamp disc B](assembly/readme/step_10.png)](assembly/cards/step_10.png)

11. **Install B and oppose the cams.** Lower the closed B disc over all six guide sleeves and onto the B journal. Point its indexed clamp screw toward the wide guide gap. Add B inner cam journal-down, then A inner cam journal-up. Their eccentric offsets face opposite ways.

    Use [P12](part_12/) · [P13](part_13/)

    [![Step 11. Install B and oppose the cams](assembly/readme/step_11.png)](assembly/cards/step_11.png)

12. **Prepare disc A.** Seat a 6704 bearing between the two A disc halves. Orient the A screw half upward and align all three clamp holes.

    Use [P14](part_14/) · [P15](part_15/)

    [![Step 12. Prepare disc A](assembly/readme/step_12.png)](assembly/cards/step_12.png)

13. **Clamp disc A.** Fit three M3 nuts and three M3 × 6 countersunk screws. Seat the heads flush with the upward-facing screw half.

    [![Step 13. Clamp disc A](assembly/readme/step_13.png)](assembly/cards/step_13.png)

14. **Install A and close its cam.** Lower disc A onto the six guides and the A journal with the indexed clamp screw toward the same wide gap. Fit the A outer cam journal-down.

    Use [P16](part_16/)

    [![Step 14. Install A and close its cam](assembly/readme/step_14.png)](assembly/cards/step_14.png)

15. **Fit the finishing plate and carriers.** Lower the nut-side square plate, one-piece black 6810 carrier core and one-piece teal shaft nut carrier. Seat the six guide sleeves in the matching recesses. Keep both sets of mounting pockets facing up.

    Use [P17](part_17/) · [P18](part_18/) · [P19](part_19/)

    [![Step 15. Fit the finishing plate and carriers](assembly/readme/step_15.png)](assembly/cards/step_15.png)

16. **Load the finishing nuts.** Seat eight M3 mounting nuts in the black core and four in the turquoise shaft nut carrier before fitting the bearings and caps.

    [![Step 16. Load the finishing nuts](assembly/readme/step_16.png)](assembly/cards/step_16.png)

17. **Seat the second pair of bearings.** Lower the second 6810 onto the casing and carrier seat. Lower the remaining centred 6704 onto the shaft nut carrier.

    [![Step 17. Seat the second pair of bearings](assembly/readme/step_17.png)](assembly/cards/step_17.png)

18. **Close the nut end.** Lower the nut-side cylinder, black carrier cap and yellow two-hex-pocket end journal. Check that the two shaft screw tips reach the yellow hex pockets.

    Use [P20](part_20/) · [P21](part_21/) · [P22](part_22/)

    [![Step 18. Close the nut end](assembly/readme/step_18.png)](assembly/cards/step_18.png)

19. **Secure and turn the gearbox.** Start both shaft-tie nuts, the six guide nuts and the 30 ring nuts. Snug each group evenly, turning the shaft by hand between groups. For 30:1, mount the black inner carrier to the frame, drive the yellow centre and attach the load to the turquoise outer casing.

    [![Step 19. Secure and turn the gearbox](assembly/readme/step_19.png)](assembly/cards/step_19.png)

The assembly sequence and nut access have been checked in CAD. Physical fit and load capacity remain unverified.
