
import spidev
import time

from gpiozero import DigitalInputDevice, DigitalOutputDevice

# --------------------------------------------------
# Configuration
# --------------------------------------------------

NUM_DEVICES = 4

# Keypad BCM GPIO pins
row_pins = [4, 22, 27, 5]
col_pins = [6, 13, 19, 26]

# Keypad layout
keys = [
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D']
]

# --------------------------------------------------
# Font definitions
# Each character: 5 columns x 7 rows
# --------------------------------------------------

FONT = {
    "0": [0x3E, 0x41, 0x41, 0x41, 0x3E],
    "1": [0x00, 0x42, 0x7F, 0x40, 0x00],
    "2": [0x62, 0x51, 0x49, 0x49, 0x46],
    "3": [0x22, 0x41, 0x49, 0x49, 0x36],
    "4": [0x18, 0x14, 0x12, 0x7F, 0x10],
    "5": [0x2F, 0x49, 0x49, 0x49, 0x31],
    "6": [0x3E, 0x49, 0x49, 0x49, 0x32],
    "7": [0x01, 0x71, 0x09, 0x05, 0x03],
    "8": [0x36, 0x49, 0x49, 0x49, 0x36],
    "9": [0x26, 0x49, 0x49, 0x49, 0x3E],

    "A": [0x7E, 0x09, 0x09, 0x09, 0x7E],
    "B": [0x7F, 0x49, 0x49, 0x49, 0x36],
    "C": [0x3E, 0x41, 0x41, 0x41, 0x22],
    "D": [0x7F, 0x41, 0x41, 0x22, 0x1C],

    "*": [0x14, 0x08, 0x3E, 0x08, 0x14],
    "#": [0x14, 0x7F, 0x14, 0x7F, 0x14],
}

# --------------------------------------------------
# SPI initialization
# --------------------------------------------------

spi = spidev.SpiDev()


def write_all(register, data):
    spi.xfer2([register, data] * NUM_DEVICES)


def write_row(register, values):

    command = []

    for value in values:
        command.extend([register, value])

    spi.xfer2(command)


# --------------------------------------------------
# MAX7219 initialization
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
# Display one character on BLOCK 1 only
# --------------------------------------------------

def display_key(character):

    pattern = FONT[character]

    for row in range(8):

        bits = 0

        if row < 7:

            for col in range(5):

                if pattern[col] & (1 << row):

                    # Correct horizontal orientation
                    bits |= (1 << (6 - col))

        # Block 1 receives the character.
        # Blocks 2, 3 and 4 remain blank.
        values = [bits, 0x00, 0x00, 0x00]

        write_row(row + 1, values)


# --------------------------------------------------
# Clear all four blocks
# --------------------------------------------------

def clear_display():

    for row in range(1, 9):
        write_all(row, 0x00)


# --------------------------------------------------
# Keypad initialization
# --------------------------------------------------

rows = []
cols = []

try:

    # Configure keypad rows as outputs
    rows = [
        DigitalOutputDevice(pin, initial_value=0)
        for pin in row_pins
    ]

    # Configure keypad columns as pull-down inputs
    cols = [
        DigitalInputDevice(pin, pull_up=False)
        for pin in col_pins
    ]

    # Configure SPI
    spi.open(0, 0)
    spi.max_speed_hz = 500_000
    spi.mode = 0

    initialize()
    clear_display()

    print("Keypad + Dot Matrix Started")
    print("Press any keypad key.")
    print("The pressed key will appear on Block 1.")
    print("Press Ctrl+C to stop.")

    # --------------------------------------------------
    # Main scanning loop
    # --------------------------------------------------

    while True:

        for r, row in enumerate(rows):

            row.on()

            for c, col in enumerate(cols):

                if col.value:

                    character = keys[r][c]

                    print("Key pressed:", character)

                    display_key(character)

                    # Wait until the key is released
                    while col.value:
                        time.sleep(0.01)

            row.off()

        time.sleep(0.05)


except KeyboardInterrupt:

    print("\nProgram stopped.")


finally:

    clear_display()
    write_all(0x0C, 0x00)

    for device in rows + cols:
        device.close()

    if spi.opened:
        spi.close()

    print("GPIO and SPI resources released.")

