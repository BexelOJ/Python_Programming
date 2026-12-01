
import spidev
import time

# ==========================================
# Hardware configuration
# ==========================================

SPI_BUS = 0
SPI_DEVICE = 0
SPI_SPEED = 500_000

NUM_DEVICES = 4
DISPLAY_WIDTH = NUM_DEVICES * 8

BRIGHTNESS = 3
SCROLL_DELAY = 0.15

# ==========================================
# MAX7219 registers
# ==========================================

REG_NOOP = 0x00
REG_DECODE_MODE = 0x09
REG_INTENSITY = 0x0A
REG_SCAN_LIMIT = 0x0B
REG_SHUTDOWN = 0x0C
REG_DISPLAY_TEST = 0x0F


# ==========================================
# Character font (5 x 7)
# Each byte represents one vertical column
# ==========================================

FONT = {
    "E": [0x7F, 0x49, 0x49, 0x49, 0x41],
    "I": [0x00, 0x41, 0x7F, 0x41, 0x00],
    "L": [0x7F, 0x40, 0x40, 0x40, 0x40],
    "a": [0x20, 0x54, 0x54, 0x54, 0x78],
    "b": [0x7F, 0x48, 0x44, 0x44, 0x38],
    "s": [0x48, 0x54, 0x54, 0x54, 0x20],
    " ": [0x00, 0x00, 0x00, 0x00, 0x00],
}


# ==========================================
# SPI initialization
# ==========================================

spi = spidev.SpiDev()


def write_all(register, data):
    """Write identical data to all four MAX7219 devices."""

    command = [register, data] * NUM_DEVICES
    spi.xfer2(command)


def write_row(register, values):
    """
    Write different data to each matrix.

    values are ordered from physical left to right.
    SPI sends the farthest device's data first.
    """

    command = []

    for value in values:
        command.extend([register, value])

    spi.xfer2(command)


# ==========================================
# MAX7219 initialization
# ==========================================

def initialize():
    write_all(REG_SHUTDOWN, 0x00)
    write_all(REG_DISPLAY_TEST, 0x00)
    write_all(REG_DECODE_MODE, 0x00)
    write_all(REG_SCAN_LIMIT, 0x07)
    write_all(REG_INTENSITY, BRIGHTNESS)

    # Clear all rows
    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(REG_SHUTDOWN, 0x01)

    print("MAX7219 initialized.")


# ==========================================
# Convert text into column bitmap
# ==========================================

def text_to_columns(text):

    columns = []

    for character in text:

        if character not in FONT:
            raise ValueError(f"Unsupported character: {character}")

        columns.extend(FONT[character])

        # One blank column between characters
        columns.append(0x00)

    return columns


# ==========================================
# Render one display frame
# ==========================================

def display_frame(columns, offset):

    # Framebuffer: 4 devices x 8 rows
    frame = [[0x00] * 8 for _ in range(NUM_DEVICES)]

    for device in range(NUM_DEVICES):

        for col in range(8):

            display_x = device * 8 + col
            text_x = offset + display_x

            if text_x < len(columns):

                column_data = columns[text_x]

                for row in range(7):

                    if column_data & (1 << row):
                        frame[device][row] |= (1 << col)

    # Send eight row registers to all four devices
    for row in range(8):

        register = row + 1

        values = [
            frame[device][row]
            for device in range(NUM_DEVICES)
        ]

        write_row(register, values)


# ==========================================
# Scrolling text
# ==========================================

def scroll_text(text):

    columns = text_to_columns(text)

    total_width = len(columns) + DISPLAY_WIDTH

    for offset in range(total_width):

        display_frame(columns, offset)

        time.sleep(SCROLL_DELAY)


# ==========================================
# Main application
# ==========================================

try:

    spi.open(SPI_BUS, SPI_DEVICE)

    spi.max_speed_hz = SPI_SPEED
    spi.mode = 0
    spi.bits_per_word = 8

    initialize()

    print("Displaying: EI Labs")

    while True:
        scroll_text("EI Labs")

except KeyboardInterrupt:

    print("\nDisplay stopped.")

finally:

    if spi:

        for row in range(1, 9):
            write_all(row, 0x00)

        write_all(REG_SHUTDOWN, 0x00)

        spi.close()

