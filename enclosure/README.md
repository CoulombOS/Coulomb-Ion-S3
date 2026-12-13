# Facet · Ion S3 enclosure

<p align="center"><img src="renders/assembled.png" width="640" alt="Signal red faceplate on a Carbon tray, with Ion S3 installed"></p>

A two-piece, open-face enclosure for **Ion S3 · Facet A3 RC3**. The radio fits in the left wing. The Coulomb mark opens above the module, and the right edge stays open for cables and the RGB switch. The matrix, three touch pads and sensor ports have direct access.

**76.60 × 64.70 × 14.40 mm** shell · **2 prints** · **4 fasteners** · **about 20 g** in solid PLA

The height excludes the exposed headers, fasteners and attached cables. The tallest header in the assembly model reaches 16.14 mm from the case bottom. This is a ventilated development case for desktop use. Keep it away from loose metal, dust and liquids.

## Print one of each

| Part | File | Orientation supplied |
| --- | --- | --- |
| Bottom tray | [tray.step](tray.step) | Outside down, four supports up |
| Faceplate | [face.step](face.step) | Outside down, rim and four posts up |

Open the two part files separately in a STEP-capable slicer. Use millimetres at 100% scale. [assembly.step](assembly.step) shows how the two shells fit together. It is a reference view. Printing it as one piece will fuse the seam.

| Setting | Starting point for a test print |
| --- | --- |
| Material | Plain nonconductive PLA for a fit sample, or PETG if more heat resistance is needed |
| Nozzle and layers | 0.4 mm nozzle, 0.20 mm layer height |
| Walls and skins | Three perimeters, four solid layers on each face |
| Infill | 15–20%. Most of the shape is thin wall or solid skin. |
| Supports | Start with supports off. Inspect the short bridges over the nut pockets in the slicer. |
| Bed | Allow 100 × 100 mm for one part at a time. Use first-layer compensation if the outside edges spread. |

The material estimate uses the measured solid volume of 16.0 cm³ and a nominal PLA density of 1.24 g/cm³. The slicer estimate will depend on skins, infill and the printer profile. No glue, inserts, fan or multi-colour printer is required. The face and tray can be printed in a single colour.

## Assemble

<p align="center"><img src="renders/exploded.png" width="550" alt="Face, Ion S3 and tray separated vertically in assembly order"></p>

1. Disconnect all power, the battery, cables and accessories. Check that an M2 screw passes through each printed bore. Remove brim and stringing.
2. Seat four **M2 hex nuts** in the underside pockets. The model assumes 4.0 mm across flats and 1.6 mm thickness. A strip of removable tape can hold the nuts while you turn the tray over.
3. Lower the board onto the four supports with the antenna in the wide left bay and the USB-C socket on the open right edge. The supports touch the mounting lands. Check that the nearby temperature sensor is free.
4. Lower the faceplate straight over the header rows. Align the Coulomb cutout above the radio and the slotted grille over the buzzer. Check the seam before tightening.
5. Fit four **M2 × 14 mm** fully threaded button-head screws from above, measured under the head. Use heads no wider than 3.8 mm. Start every screw, then tighten diagonally just until snug. Stop if the board bends or a screw projects beneath the tray.
6. Verify switch movement, button operation and plug seating without power. Check the [board power guide](../docs/Ion-S3-Datasheet.pdf#page=7) before connecting a battery. The battery stays outside the case.

## Access and fit

| Component side | Underside |
| :---: | :---: |
| ![Control and header access](renders/controls.png) | ![Nut pockets and seven ventilation slots](renders/underside.png) |

Press RESET and BOOT through the upper-left opening. A and B are in the lower-left opening. Use a nonconductive blunt stylus if a fingertip cannot reach a recessed switch. Press only the small actuators. The touch pads are exposed below the matrix. Keep the microphone and light sensor clear. The faceplate covers some small legends. See the [header map](../docs/Headers.csv) before wiring.

![Right side showing both I²C sockets, the switch recess and USB-C access](renders/ports.png)

The edge opening is continuous. Viewed from the right, the two I²C sockets sit beside SW5 and USB-C. Grip a plug by its housing. Disconnect power before releasing an accessory. Keep metal accessories and wiring away from the antenna.

| Geometry check | Nominal result |
| --- | --- |
| Mounting pattern | 49.40 × 46.80 mm, four Ø2.45 mm printed bores |
| Board support | 1.60 mm board, 4.20 mm beneath its underside to the tray floor |
| Minimum component-envelope clearance | 0.43 mm at J9–J11 across 207 modeled components |
| Nearest support to TH1 | 0.445 mm clearance |
| USB-C straight insertion | 13.5 × 7.0 mm test envelope, 0.55 mm minimum remaining clearance |
| I²C plug insertion | 8.0 × 4.8 mm per socket, at least 1.10 mm remaining |
| Battery plug | 7.6 × 6.5 mm vertical test envelope, 0.475 mm remaining |
| Button and touch access | Ø8 mm vertical probes to all four keys and Ø10 mm probes to all three pads |
| Case geometry | Two valid closed solids, no solid overlap, STEP parts reimported at print orientation |

These are nominal CAD checks. The plug envelopes represent example housings. Compare larger plugs, crimp housings and cable bends with the actual hardware. Solder tails, printer variation and part tolerances can consume the gaps. The case has not been physically printed, fit-tested, thermally qualified or RF-tested.

## Adapt the design

[Parametric CadQuery source](facet.py) · [Dimensions and solid volumes](dimensions.json) · [Board reference](../docs/Ion-S3-Datasheet.pdf#page=11)

Run `python3 facet.py` in an environment with CadQuery 2.8.0. It writes the two oriented parts, assembly and dimension report to `build/`. The origin is the upper-left of the nominal board outline. Dimensions increase to the right and down in the feature list. CAD Y is negative downward. Z is zero on the component-side surface. Keep the shoulder spacing matched to the board when changing print compensation. Recheck clearance after editing.

Coulomb Team · Designed by Anas Wagih · Facet case revision 01
