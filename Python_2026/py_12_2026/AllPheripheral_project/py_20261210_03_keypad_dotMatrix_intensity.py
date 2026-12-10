
import spidev
import time

from gpiozero import (
    DigitalInputDevice,
    DigitalOutputDevice,
    Button
)


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

NUM_DEVICES = 4

# MAX7219 intensity
intensity = 3
MIN_INTENSITY = 0
MAX_INTENSITY = 15

# Keypad BCM GPIO pins
row_pins = [4, 22, 27, 5]
col_pins = [6, 13, 19, 26]

# Intensity switch GPIO pins
INTENSITY_UP = 23
INTENSITY_DOWN = 25

# Keypad layout
keys = [
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D']
]


# --------------------------------------------------
# FONT DEFINITIONS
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
# SPI INITIALIZATION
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
# MAX7219 INITIALIZATION
# --------------------------------------------------

def initialize():

    write_all(0x0C, 0x00)
    write_all(0x0F, 0x00)
    write_all(0x09, 0x00)
    write_all(0x0B, 0x07)

    write_all(0x0A, intensity)

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x01)


# --------------------------------------------------
# INTENSITY CONTROL
# --------------------------------------------------

def increase_intensity():

    global intensity

    if intensity < MAX_INTENSITY:

        intensity += 1

        write_all(0x0A, intensity)

        print("Intensity increased:", intensity)

    else:

        print("Maximum intensity reached:", intensity)


def decrease_intensity():

    global intensity

    if intensity > MIN_INTENSITY:

        intensity -= 1

        write_all(0x0A, intensity)

        print("Intensity decreased:", intensity)

    else:

        print("Minimum intensity reached:", intensity)


# --------------------------------------------------
# DISPLAY ONE CHARACTER ON BLOCK 1
# --------------------------------------------------

def display_key(character):

    pattern = FONT[character]

    for row in range(8):

        bits = 0

        if row < 7:

            for col in range(5):

                if pattern[col] & (1 << row):

                    bits |= (1 << (6 - col))

        # Block 1 displays character.
        # Blocks 2, 3 and 4 remain blank.

        values = [bits, 0x00, 0x00, 0x00]

        write_row(row + 1, values)


# --------------------------------------------------
# CLEAR ALL FOUR BLOCKS
# --------------------------------------------------

def clear_display():

    for row in range(1, 9):
        write_all(row, 0x00)


# --------------------------------------------------
# MAIN INITIALIZATION
# --------------------------------------------------

rows = []
cols = []

intensity_up = None
intensity_down = None

try:

    # Keypad rows: outputs
    rows = [
        DigitalOutputDevice(pin, initial_value=0)
        for pin in row_pins
    ]

    # Keypad columns: pull-down inputs
    cols = [
        DigitalInputDevice(pin, pull_up=False)
        for pin in col_pins
    ]

    # Intensity switches: pull-up inputs
    intensity_up = Button(
        INTENSITY_UP,
        pull_up=True,
        bounce_time=0.15
    )

    intensity_down = Button(
        INTENSITY_DOWN,
        pull_up=True,
        bounce_time=0.15
    )

    # SPI configuration
    spi.open(0, 0)

    spi.max_speed_hz = 500_000
    spi.mode = 0

    # Initialize display
    initialize()
    clear_display()

    print("--------------------------------")
    print("Keypad + MAX7219 Started")
    print("--------------------------------")

    print("Keypad: Press any key")
    print("GPIO 23: Increase intensity")
    print("GPIO 25: Decrease intensity")
    print("Initial intensity:", intensity)

    print("Press Ctrl+C to stop.")

    # Previous switch states
    previous_up = False
    previous_down = False

    # --------------------------------------------------
    # MAIN LOOP
    # --------------------------------------------------

    while True:

        # ----------------------------------------------
        # INTENSITY SWITCH SCANNING
        # ----------------------------------------------

        current_up = intensity_up.is_pressed
        current_down = intensity_down.is_pressed

        # Detect new press on GPIO 23
        if current_up and not previous_up:

            increase_intensity()

        # Detect new press on GPIO 25
        if current_down and not previous_down:

            decrease_intensity()

        previous_up = current_up
        previous_down = current_down

        # ----------------------------------------------
        # KEYPAD SCANNING
        # ----------------------------------------------

        for r, row in enumerate(rows):

            row.on()

            for c, col in enumerate(cols):

                if col.value:

                    character = keys[r][c]

                    print("Key pressed:", character)

                    display_key(character)

                    # Wait until key is released
                    while col.value:

                        time.sleep(0.01)

            row.off()

        time.sleep(0.05)


except KeyboardInterrupt:

    print("\nProgram stopped.")


finally:

    if spi.opened:

        clear_display()

        write_all(0x0C, 0x00)

    # Release keypad GPIO
    for device in rows + cols:
        device.close()

    # Release intensity switches
    if intensity_up is not None:
        intensity_up.close()

    if intensity_down is not None:
        intensity_down.close()

    if spi.opened:
        spi.close()

    print("GPIO and SPI resources released.")

