
import spidev
import time

NUM_DEVICES = 4

FONT = {
    "H": [0x7F, 0x08, 0x08, 0x08, 0x7F],
    "E": [0x7F, 0x49, 0x49, 0x49, 0x41],
    "L": [0x7F, 0x40, 0x40, 0x40, 0x40],
    "O": [0x3E, 0x41, 0x41, 0x41, 0x3E],
    " ": [0, 0, 0, 0, 0],
}

spi = spidev.SpiDev()


def write_all(register, data):
    spi.xfer2([register, data] * NUM_DEVICES)


def write_row(register, values):
    command = []

    for value in values:
        command.extend([register, value])

    spi.xfer2(command)


def initialize():
    write_all(0x0C, 0x00)
    write_all(0x0F, 0x00)
    write_all(0x09, 0x00)
    write_all(0x0B, 0x07)
    write_all(0x0A, 0x03)

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x01)


def display_text(text):

    columns = []

    for char in text:
        columns.extend(FONT[char])
        columns.append(0)

    columns = columns[:32]

    # Center the text on the 32-column display
    start = (32 - len(columns)) // 2

    framebuffer = [[0] * 8 for _ in range(4)]

    for index, column_data in enumerate(columns):

        x = start + index
        device = x // 8
        local_x = x % 8

        for y in range(7):
            if column_data & (1 << y):
                framebuffer[device][y] |= (1 << local_x)

    for row in range(8):

        values = [
            framebuffer[device][row]
            for device in range(4)
        ]

        write_row(row + 1, values)


try:
    spi.open(0, 0)
    spi.max_speed_hz = 500_000
    spi.mode = 0

    initialize()
    display_text("HELLO")

    print("HELLO displayed. Press Ctrl+C to exit.")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopped.")

finally:
    if spi:
        for row in range(1, 9):
            write_all(row, 0)

        write_all(0x0C, 0)
        spi.close()
