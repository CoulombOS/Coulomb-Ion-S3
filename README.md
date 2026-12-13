<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/ion-s3-reverse.svg">
  <img src="images/ion-s3-signature.svg" width="232" alt="Ion S3 by Coulomb">
</picture></p>
<p align="center"><strong>Wireless sensing, tinyML and interactive projects</strong><br>Designed by Anas Wagih</p>
<p align="center"><a href="docs/Ion-S3-Datasheet.pdf">Datasheet · Rev 01 · 32 pages</a> · <a href="docs/Ion-S3-Schematics.pdf">Schematics</a> · <a href="docs/GPIO.csv">GPIO map</a> · <a href="docs/Headers.csv">Header pinout</a> · <a href="enclosure/">Enclosure</a> · <a href="LICENSE">CERN-OHL-S-2.0</a></p>

<p align="center"><img src="images/ion-s3-hero.png" width="600" alt="Ion S3 with the antenna to the left, five rows of RGB pixels and three touch controls"></p>

# Ion S3 by Coulomb

Ion S3 is a 65 × 60 mm ESP32-S3 development board for projects that sense motion, sound, light and touch. Use the microphone to capture an audio window, run a small classifier on the processor and show its result on the 45-pixel RGB display. For a simpler first project, map a tilt gesture to a moving dot.

**Coulomb Team** · **Facet A3 RC3** · **Eight schematic sheets** · **Engineering sample**

| Component side · USB-C on the right | Underside · antenna on the right |
| :---: | :---: |
| ![Ion S3 front with matrix, sensors and sockets](images/assembled-top.png) | ![Ion S3 underside with the power circuits](images/assembled-bottom.png) |

## Start here

| Task | Files and datasheet pages |
| --- | --- |
| Recover a board over USB | [Boot sequence and memory settings](docs/Ion-S3-Datasheet.pdf#page=4) · p. 4 |
| Wire a sensor or servo | [Header contacts](docs/Headers.csv) · [Socket diagrams](docs/Ion-S3-Datasheet.pdf#page=5) · pp. 5–6 |
| Choose a supply | [Power paths and battery precautions](docs/Ion-S3-Datasheet.pdf#page=7) · p. 7 |
| Address the display | [Pixel order and startup sequence](docs/Ion-S3-Datasheet.pdf#page=8) · p. 8 |
| Read the sensors | [Firmware notes](firmware/) · [Full GPIO map](docs/GPIO.csv) · pp. 9–10 |
| Design a case | [Mounting holes, port centres and antenna clearance](docs/Ion-S3-Datasheet.pdf#page=11) · pp. 11–12 |
| Test a first sample | [Probe guide and bring-up checklist](docs/Ion-S3-Datasheet.pdf#page=13) · p. 13 |

[Identify components](docs/Ion-S3-Datasheet.pdf#page=15) · [Trace power paths](docs/Ion-S3-Datasheet.pdf#page=16) · [Read the BMI320](docs/Ion-S3-Datasheet.pdf#page=19) · [Plan an audio model](docs/Ion-S3-Datasheet.pdf#page=20) · [Troubleshoot](docs/Ion-S3-Datasheet.pdf#page=23)

## Hardware

```text
BMI320 motion ── I²C ─┐                     ┌── RGB matrix · 5 × 9
Microphone ───── PDM ─┤                     ├── Piezo and servo signals
Light sensor ─── ADC ─┼── ESP32-S3-WROOM ───┼── USB-C device
Three touch pads ─────┤                     ├── Wi-Fi and Bluetooth LE
A and B buttons ──────┘                     └── Analog, SPI, I²C and UART
```

| Subsystem | Design |
| --- | --- |
| Processor | ESP32-S3-WROOM-1-N8R8 · dual-core Xtensa LX7 |
| Memory | 8 MB quad SPI flash · 8 MB octal PSRAM |
| Display | 45 XL-1615 RGB pixels in one chain · OFF/AUTO hardware switch |
| Sensing | BMI320 motion sensor · LMD2718T271-OA5 PDM microphone · PT19-21C light sensor |
| Controls | Three 8 mm touch pads · A and B keys · BOOT and RESET · passive piezo |
| Expansion | Four 8-contact sockets · two 4-contact I²C sockets · two servo outputs |
| Power | USB-C · protected single-cell LiPo input · independent servo supply |
| Mechanical | 65 × 60 mm body · four Ø2.70 mm holes on a 49.40 × 46.80 mm pattern |

## Power and first use

Start with **SW5 OFF**, the battery disconnected and no loads attached. Use a suitable current-limited 5 V source. The charger shares its input budget with the system. Full white on all 45 pixels exceeds the USB-only budget. See the [display limits](docs/Ion-S3-Datasheet.pdf#page=8) before enabling AUTO.

- **Battery** — J2 is a two-pin JST PH socket. Verify pin 1 positive and pin 2 ground with a meter. The board thermistor measures local board temperature. Read the charging precautions on page 7 before connecting a pack.
- **Logic** — Use 3.3 V signals. Only J7.4 and J7.5 accept 5 V through the input buffer.
- **Servos** — Supply regulated 5 V separately at J11.3 with ground on J11.1. A4 and A5 share their pins with the servo signals.

<p align="center"><img src="images/ion-s3-profile.png" width="480" alt="Angled view of the Ion S3 assembly"></p>

## Printable enclosure

<p align="center"><a href="enclosure/"><img src="enclosure/renders/assembled.png" width="520" alt="Facet enclosure with Ion S3 installed"></a></p>

The **Facet** case uses two prints and four M2 screws. The open face keeps the RGB matrix, touch pads and headers accessible. The radio sits in its own side bay. [Print files, fit checks and assembly instructions](enclosure/)

## Read the schematics

Browse the [circuit reference](docs/Ion-S3-Schematics.pdf) or open the [schematic sources](hardware/) in KiCad. Start with **Ion S3.kicad_sch** and keep the other sheets, symbol library and worksheet together.

| Sheet | Circuit | Start here |
| :--- | :--- | :--- |
| [00](docs/Ion-S3-Schematics.pdf#page=1) | Engineering index | Sheet navigation and power paths |
| [01](docs/Ion-S3-Schematics.pdf#page=2) | Compute and boot | U1, straps, reset and battery monitor |
| [02](docs/Ion-S3-Schematics.pdf#page=3) | USB-C and battery | J1, J2, protection and BQ24072 |
| [03](docs/Ion-S3-Schematics.pdf#page=4) | Logic and display power | 3.3 V regulation, RGB power and SW5 |
| [04](docs/Ion-S3-Schematics.pdf#page=5) | Motion, sound and touch | Sensors, buttons and piezo |
| [05](docs/Ion-S3-Schematics.pdf#page=6) | Maker connections | J3–J11 and buffered inputs |
| [06](docs/Ion-S3-Schematics.pdf#page=7) | RGB display | D1–D45 and auxiliary power |
| [07](docs/Ion-S3-Schematics.pdf#page=8) | Test access | Sixteen test points and initial checks |

The eight sheets passed KiCad electrical rules checking. The reference contains 123 connected nets, 663 connected pins and 19 intentional no-connects. Charging, thermal limits, radio performance and inference speed still need testing on assembled boards.

## License

The Ion S3 schematics are published under the [CERN Open Hardware Licence Version 2 — Strongly Reciprocal](LICENSE). See the [notices](NOTICE.md) for attribution.
