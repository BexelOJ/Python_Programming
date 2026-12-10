
import spidev
import time

NUM_DEVICES = 4

# --------------------------------------------------
# Font definitions
# --------------------------------------------------

FONT = {
    "H": [0x7F, 0x08, 0x08, 0x08, 0x7F],
    "E": [0x7F, 0x49, 0x49, 0x49, 0x41],
    "L": [0x7F, 0x40, 0x40, 0x40, 0x40],
    "O": [0x3E, 0x41, 0x41, 0x41, 0x3E],
}

# --------------------------------------------------
# SPI initialization
# --------------------------------------------------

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
# Initialize all four MAX7219 devices
# --------------------------------------------------

def initialize():

    write_all(0x0C, 0x00)  # Shutdown
    write_all(0x0F, 0x00)  # Display test OFF
    write_all(0x09, 0x00)  # No decoding
    write_all(0x0B, 0x07)  # Scan all 8 rows
    write_all(0x0A, 0x03)  # Brightness

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x01)  # Normal operation


# --------------------------------------------------
# Display letters
# --------------------------------------------------

def display_letters():

    letters = ["H", "E", "L", "O"]

    for row in range(8):

        values = []

        for letter in letters:

            pattern = FONT[letter]

            # Center the 5-column letter in an 8-column block
            if row < 7:

                bits = 0

                for col in range(5):

                    if pattern[col] & (1 << row):

                        # Reverse horizontal column mapping
                        bits |= (1 << (6 - col))

                values.append(bits)

            else:
                values.append(0)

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

    print("D1: H | D2: E | D3: L | D4: O")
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

