
import spidev
import time

# =====================================
# Hardware configuration
# =====================================

SPI_BUS = 0
SPI_DEVICE = 0
SPI_SPEED = 500_000

NUM_DEVICES = 4
WIDTH = 32

BRIGHTNESS = 3
SCROLL_DELAY = 0.12

# =====================================
# MAX7219 registers
# =====================================

REG_DECODE = 0x09
REG_INTENSITY = 0x0A
REG_SCAN_LIMIT = 0x0B
REG_SHUTDOWN = 0x0C
REG_DISPLAY_TEST = 0x0F

# =====================================
# 5 x 7 font
# Each byte represents one column
# =====================================

FONT = {
    "H": [0x7F, 0x08, 0x08, 0x08, 0x7F],
    "E": [0x7F, 0x49, 0x49, 0x49, 0x41],
    "L": [0x7F, 0x40, 0x40, 0x40, 0x40],
    "O": [0x3E, 0x41, 0x41, 0x41, 0x3E],
    "W": [0x7F, 0x20, 0x18, 0x20, 0x7F],
    "R": [0x7F, 0x09, 0x19, 0x29, 0x46],
    "D": [0x7F, 0x41, 0x41, 0x22, 0x1C],
    " ": [0, 0, 0, 0, 0],
}

# =====================================
# SPI
# =====================================

spi = spidev.SpiDev()


def write_all(register, data):
    spi.xfer2([register, data] * NUM_DEVICES)


def write_row(register, values):

    command = []

    # Preserve the corrected device ordering
    for value in values:
        command.extend([register, value])

    spi.xfer2(command)


# =====================================
# Initialize MAX7219
# =====================================

def initialize():

    write_all(REG_SHUTDOWN, 0x00)
    write_all(REG_DISPLAY_TEST, 0x00)
    write_all(REG_DECODE, 0x00)
    write_all(REG_SCAN_LIMIT, 0x07)
    write_all(REG_INTENSITY, BRIGHTNESS)

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(REG_SHUTDOWN, 0x01)


# =====================================
# Convert text into columns
# =====================================

def text_to_columns(text):

    columns = []

    for character in text:

        columns.extend(FONT[character])
        columns.append(0x00)

    return columns


# =====================================
# Display one frame
# =====================================

def display_frame(columns, offset):

    framebuffer = [
        [0x00] * 8
        for _ in range(NUM_DEVICES)
    ]

    for x in range(WIDTH):

        source_x = offset + x

        if source_x >= len(columns):
            continue

        device = x // 8
        local_x = x % 8

        column_data = columns[source_x]

        for y in range(7):

            if column_data & (1 << y):
                framebuffer[device][y] |= (1 << local_x)

    for row in range(8):

        values = [
            framebuffer[device][row]
            for device in range(NUM_DEVICES)
        ]

        write_row(row + 1, values)


# =====================================
# Scroll D4 -> D1
# =====================================

def scroll_text(text):

    columns = text_to_columns(text)

    # Start outside D4 and finish outside D1
    total_frames = len(columns) + WIDTH

    for offset in range(total_frames):

        display_frame(columns, offset)
        time.sleep(SCROLL_DELAY)


# =====================================
# Main
# =====================================

try:

    spi.open(SPI_BUS, SPI_DEVICE)
    spi.max_speed_hz = SPI_SPEED
    spi.mode = 0

    initialize()

    print("MAX7219 ready")
    print("Scrolling HELLO WORLD: D4 -> D1")

    while True:
        scroll_text("HELLO WORLD")

except KeyboardInterrupt:

    print("\nDisplay stopped")

finally:

    if spi:

        for row in range(1, 9):
            write_all(row, 0x00)

        write_all(REG_SHUTDOWN, 0x00)
        spi.close()

