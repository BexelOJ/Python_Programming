
from gpiozero import DigitalInputDevice, DigitalOutputDevice, Button
from time import sleep
import spidev


# =====================================================
# MAX7219 CONFIGURATION
# =====================================================

NUM_DEVICES = 4

INTENSITY = 3
MIN_INTENSITY = 0
MAX_INTENSITY = 15

spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 500000
spi.mode = 0


def write_all(register, data):
    """Send the same register/data to all MAX7219 devices."""
    spi.xfer2([register, data] * NUM_DEVICES)


def write_row(register, values):
    """Write one row to each cascaded MAX7219 device."""
    data = []

    for value in values:
        data.extend([register, value])

    spi.xfer2(data)


def initialize_display():
    write_all(0x0F, 0x00)       # Display test OFF
    write_all(0x0C, 0x01)       # Shutdown OFF (normal operation)
    write_all(0x09, 0x00)       # Decode mode OFF
    write_all(0x0B, 0x07)       # Scan all 8 rows
    write_all(0x0A, INTENSITY)  # Initial intensity

    for row in range(1, 9):
        write_row(row, [0x00] * NUM_DEVICES)


# =====================================================
# CHARACTER FONT
# =====================================================

FONT = {
    '0': [0x3C, 0x42, 0x46, 0x4A, 0x52, 0x62, 0x3C, 0x00],
    '1': [0x08, 0x18, 0x28, 0x08, 0x08, 0x08, 0x3E, 0x00],
    '2': [0x3C, 0x42, 0x02, 0x0C, 0x30, 0x40, 0x7E, 0x00],
    '3': [0x3C, 0x42, 0x02, 0x1C, 0x02, 0x42, 0x3C, 0x00],
    '4': [0x04, 0x0C, 0x14, 0x24, 0x44, 0x7E, 0x04, 0x00],
    '5': [0x7E, 0x40, 0x40, 0x7C, 0x02, 0x42, 0x3C, 0x00],
    '6': [0x1C, 0x20, 0x40, 0x7C, 0x42, 0x42, 0x3C, 0x00],
    '7': [0x7E, 0x02, 0x04, 0x08, 0x10, 0x10, 0x10, 0x00],
    '8': [0x3C, 0x42, 0x42, 0x3C, 0x42, 0x42, 0x3C, 0x00],
    '9': [0x3C, 0x42, 0x42, 0x3E, 0x02, 0x04, 0x38, 0x00],

    'A': [0x18, 0x24, 0x42, 0x42, 0x7E, 0x42, 0x42, 0x00],
    'B': [0x7C, 0x42, 0x42, 0x7C, 0x42, 0x42, 0x7C, 0x00],
    'C': [0x3C, 0x42, 0x40, 0x40, 0x40, 0x42, 0x3C, 0x00],
    'D': [0x78, 0x44, 0x42, 0x42, 0x42, 0x44, 0x78, 0x00],

    '*': [0x00, 0x24, 0x18, 0x7E, 0x18, 0x24, 0x00, 0x00],
    '#': [0x24, 0x24, 0x7E, 0x24, 0x7E, 0x24, 0x24, 0x00]
}


def display_key(character):
    """Display a pressed keypad character on the first matrix."""

    if character not in FONT:
        return

    glyph = FONT[character]

    for row, bits in enumerate(glyph, start=1):
        write_row(row, [bits, 0x00, 0x00, 0x00])


def clear_display():
    for row in range(1, 9):
        write_row(row, [0x00] * NUM_DEVICES)


# =====================================================
# KEYPAD CONFIGURATION
# =====================================================

KEYPAD = [
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D']
]

ROW_PINS = [4, 22, 27, 5]
COL_PINS = [6, 13, 19, 26]

rows = [
    DigitalOutputDevice(pin, initial_value=0)
    for pin in ROW_PINS
]

columns = [
    DigitalInputDevice(pin, pull_up=False)
    for pin in COL_PINS
]


# =====================================================
# INTENSITY SWITCHES
# =====================================================

# GPIO 23: Decrease intensity
# GPIO 25: Increase intensity

switch_23 = Button(23, pull_up=True, bounce_time=0.15)
switch_25 = Button(25, pull_up=True, bounce_time=0.15)


def decrease_intensity():
    global INTENSITY

    if INTENSITY > MIN_INTENSITY:
        INTENSITY -= 1
        write_all(0x0A, INTENSITY)

        print(f"Intensity decreased: {INTENSITY}")
    else:
        print("Minimum intensity reached")


def increase_intensity():
    global INTENSITY

    if INTENSITY < MAX_INTENSITY:
        INTENSITY += 1
        write_all(0x0A, INTENSITY)

        print(f"Intensity increased: {INTENSITY}")
    else:
        print("Maximum intensity reached")


# =====================================================
# KEYPAD SCANNING
# =====================================================

def scan_keypad():

    for row_index, row in enumerate(rows):

        row.on()
        sleep(0.001)

        for col_index, column in enumerate(columns):

            if column.value:

                character = KEYPAD[row_index][col_index]

                print(f"Key pressed: {character}")

                display_key(character)

                # Wait until key is released
                while column.value:
                    sleep(0.02)

                row.off()
                return

        row.off()


# =====================================================
# MAIN PROGRAM
# =====================================================

try:

    initialize_display()

    print("--------------------------------")
    print("Keypad + MAX7219 System Started")
    print("--------------------------------")
    print("GPIO 23: Decrease intensity")
    print("GPIO 25: Increase intensity")
    print("Initial intensity:", INTENSITY)
    print("Press CTRL+C to exit")

    previous_23 = False
    previous_25 = False

    while True:

        # ---------------------------------------------
        # GPIO 23: DECREASE INTENSITY
        # ---------------------------------------------

        current_23 = switch_23.is_pressed

        if current_23 and not previous_23:
            decrease_intensity()

        previous_23 = current_23

        # ---------------------------------------------
        # GPIO 25: INCREASE INTENSITY
        # ---------------------------------------------

        current_25 = switch_25.is_pressed

        if current_25 and not previous_25:
            increase_intensity()

        previous_25 = current_25

        # ---------------------------------------------
        # KEYPAD SCAN
        # ---------------------------------------------

        scan_keypad()

        sleep(0.02)


except KeyboardInterrupt:
    print("\nProgram stopped by user")


finally:

    clear_display()
    write_all(0x0C, 0x00)  # MAX7219 shutdown

    for row in rows:
        row.close()

    for column in columns:
        column.close()

    switch_23.close()
    switch_25.close()

    spi.close()

    print("GPIO and SPI resources released")



