
from gpiozero import DigitalInputDevice, DigitalOutputDevice
from time import sleep

from luma.core.interface.serial import spi, noop
from luma.led_matrix.device import max7219
from luma.core.render import canvas


# --------------------------------------------------
# KEYPAD CONFIGURATION (BCM GPIO)
# --------------------------------------------------

row_pins = [4, 22, 27, 5]
col_pins = [6, 13, 19, 26]

keys = [
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D']
]


# --------------------------------------------------
# GPIO INITIALIZATION
# --------------------------------------------------

rows = [
    DigitalOutputDevice(pin, initial_value=1)
    for pin in row_pins
]

cols = [
    DigitalInputDevice(pin, pull_up=True)
    for pin in col_pins
]


# --------------------------------------------------
# MAX7219 DOT MATRIX INITIALIZATION
# --------------------------------------------------

serial = spi(
    port=0,
    device=0,
    gpio=noop()
)

device = max7219(
    serial,
    cascaded=1,
    block_orientation=0,
    rotate=0
)

device.contrast(16)


# --------------------------------------------------
# DISPLAY FUNCTION
# --------------------------------------------------

def display_key(key):

    with canvas(device) as draw:

        draw.text(
            (1, 0),
            key,
            fill="white"
        )


# --------------------------------------------------
# KEYPAD SCANNING
# --------------------------------------------------

def scan_keypad():

    for row_index, row in enumerate(rows):

        row.off()

        sleep(0.005)

        for col_index, col in enumerate(cols):

            if not col.value:

                key = keys[row_index][col_index]

                row.on()

                return key

        row.on()

    return None


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

print("Keypad + Dot Matrix started")
print("Press a keypad button")
print("Press CTRL+C to exit")


try:

    previous_key = None

    while True:

        key = scan_keypad()

        if key is not None:

            if key != previous_key:

                print("Key pressed:", key)

                display_key(key)

                previous_key = key

            while scan_keypad() is not None:
                sleep(0.02)

            previous_key = None

        sleep(0.02)


except KeyboardInterrupt:

    print("\nProgram terminated")


finally:

    device.clear()

    device.hide()

    for row in rows:
        row.close()

    for col in cols:
        col.close()

