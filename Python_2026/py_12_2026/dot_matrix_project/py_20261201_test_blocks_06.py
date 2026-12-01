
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

def display_text(message):
    columns = []

    for char in message:
        columns.extend(FONT[char])
        columns.append(0)

    # Fit text into 32 columns
    columns = columns[:32]

    # Center horizontally
    start = (32 - len(columns)) // 2

    framebuffer = [[0] * 8 for _ in range(NUM_DEVICES)]

    for index, column_data in enumerate(columns):
        x = start + index

        device = x // 8
        local_x = x % 8

        for y in range(7):
            if column_data & (1 << y):
                framebuffer[device][y] |= (1 << local_x)

    # Send rows to all four devices
    for row in range(8):
        values = [
            framebuffer[device][row]
            for device in range(NUM_DEVICES)
        ]

        write_row(row + 1, values)

try:
    spi.open(0, 0)
    spi.max_speed_hz = 500_000
    spi.mode = 0

    initialize()
    display_text("HELLO")

    print("HELLO displayed across D1-D4.")
    print("Press Ctrl+C to stop.")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopped.")

finally:
    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x00)
    spi.close()
