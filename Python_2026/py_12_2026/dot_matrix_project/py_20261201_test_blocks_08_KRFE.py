
import spidev
import time

NUM_DEVICES = 4

# --------------------------------------------------
# Font definitions
# --------------------------------------------------

FONT = {
    "K": [0x7F, 0x08, 0x14, 0x22, 0x41],
    "R": [0x7F, 0x09, 0x19, 0x29, 0x46],
    "F": [0x7F, 0x09, 0x09, 0x09, 0x01],
    "E": [0x7F, 0x49, 0x49, 0x49, 0x41],
}

spi = spidev.SpiDev()

# --------------------------------------------------
# MAX7219 communication functions
# --------------------------------------------------

def write_all(register, data):
    spi.xfer2([register, data] * NUM_DEVICES)


def write_row(register, values):
    command = []

    for value in values:
        command.extend([register, value])

    spi.xfer2(command)


# --------------------------------------------------
# Initialize MAX7219 devices
# --------------------------------------------------

def initialize():

    write_all(0x0C, 0x00)
    write_all(0x0F, 0x00)
    write_all(0x09, 0x00)
    write_all(0x0B, 0x07)
    write_all(0x0A, 0x03)

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x01)


# --------------------------------------------------
# Display letters
# --------------------------------------------------

def display_letters():

    letters = ["K", "R", "F", "E"]

    for row in range(8):

        values = []

        for letter in letters:

            pattern = FONT[letter]

            bits = 0

            if row < 7:

                for col in range(5):

                    if pattern[col] & (1 << row):

                        # Corrected horizontal column mapping
                        bits |= (1 << (6 - col))

            values.append(bits)

        write_row(row + 1, values)


# --------------------------------------------------
# Main program
# --------------------------------------------------

try:

    spi.open(0, 0)

    spi.max_speed_hz = 500_000
    spi.mode = 0

    initialize()
    display_letters()

    print("D1: K | D2: R | D3: F | D4: E")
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

