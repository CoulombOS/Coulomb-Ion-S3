# Ion S3 programming notes

[Board overview](../README.md) · [GPIO map](../docs/GPIO.csv) · [Header contacts](../docs/Headers.csv)

## First connection

1. Select an ESP32-S3 target with 8 MB quad SPI flash and 8 MB octal PSRAM. Leave GPIO35–37 reserved for memory.
2. Set SW5 to OFF. Leave the battery and servo inputs disconnected. Use a USB data cable and a suitable current-limited power source.
3. Hold BOOT, press and release RESET, then release BOOT. Select the native USB download port. Write the application and reset.
4. Check the detected memory sizes and a cold boot before allocating large audio or inference buffers.

## A first motion project

Poll the BMI320 at 7-bit address 0x68 with SDA on GPIO41 and SCL on GPIO42. Start at 100 kHz. Check the sensor identity and initialize it with a BMI320-compatible driver. The interrupt pins are unused. Measure stationary readings with the board flat, then tilt each edge to determine the axis directions.

The first pixel is at the upper left when USB-C faces right. For a zero-based row and column, use **9 × row + column** on even rows and **9 × row + (8 − column)** on odd rows. Clamp the column to 0–8 and the row to 0–4.

## Display sequencing

GPIO45 is a boot strap. Keep it low at reset and hold GPIO40 low until display power is stable. SW5 in AUTO allows GPIO45 to enable the display. OFF overrides software. The switch position cannot be read back.

Check the [power and display notes](../docs/Ion-S3-Datasheet.pdf#page=7) before enabling the matrix. Start with a single dim pixel. Send 45 GRB words and refresh the complete frame after re-enabling power. To stop, transmit black, hold data low and clear GPIO45.

## Shared pins

| Function | GPIO | Constraint |
| --- | --- | --- |
| PDM microphone | 38 clock, 39 data | I2S0 receive, LR low. Start with a 2.4 MHz clock. |
| Touch | 11, 12, 13 | Calibrate each pad with the final cover in place. |
| A / B | 47, 48 | Active low. Shared with J7.6 and J7.7. |
| Ambient light | 9 | Blank the matrix before sampling ADC1 channel 8. |
| Battery voltage | 8 | Use calibrated ADC readings and account for the 2:1 divider. |
| Piezo | 21 | Try 4 kHz PWM. Silence it for microphone measurements. |
| Servo 1 / 2 | 6, 7 | Shared with A4 and A5. Separate servo power is required. |

These are integration notes for an engineering sample. The procedures still require a physical board test.
