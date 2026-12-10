
import spidev
import RPi.GPIO as GPIO
import time

# --------------------------------------------------
# Configuration
# --------------------------------------------------

NUM_DEVICES = 4

SWITCH_DECREASE = 23
SWITCH_INCREASE = 25

MIN_INTENSITY = 0
MAX_INTENSITY = 15

intensity = 3

# --------------------------------------------------
# Font definitions
# --------------------------------------------------

FONT = {
    "H": [0x7F, 0x08, 0x08, 0x08, 0x7E],
    "E": [0x7F, 0x49, 0x49, 0x49, 0x41],
    "L": [0x7F, 0X40, 0x40, 0x40, 0x40],
    "O": [0x3E, 0x41, 0x41, 0x41, 0x3E],
}

spi = spidev.SpiDev()

# --------------------------------------------------
# MAX7219 communication
# --------------------------------------------------

def write_all(register, data):
    spi.xfer2([register, data] * NUM_DEVICES)


def write_row(register, values):

    command = []

    for value in values:
        command.extend([register, value])

    spi.xfer2(command)


# --------------------------------------------------
# Initialize MAX7219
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
# Display KRFE
# --------------------------------------------------

def display_letters():

    letters = ["H", "E", "L", "O"]

    for row in range(8):

        values = []

        for letter in letters:

            pattern = FONT[letter]
            bits = 0

            if row < 7:

                for col in range(5):

                    if pattern[col] & (1 << row):
                        bits |= (1 << (6 - col))

            values.append(bits)

        write_row(row + 1, values)

# --------------------------------------------------
# Change display intensity
# --------------------------------------------------

def change_intensity(value):

    global intensity

    intensity = max(MIN_INTENSITY, min(MAX_INTENSITY, value))

    write_all(0x0A, intensity)

    print(f"Display intensity: {intensity}/15")


# --------------------------------------------------
# Main program
# --------------------------------------------------

try:

    # Configure GPIO
    GPIO.setmode(GPIO.BCM)

    GPIO.setup(
        SWITCH_DECREASE,
        GPIO.IN,
        pull_up_down=GPIO.PUD_UP
    )

    GPIO.setup(
        SWITCH_INCREASE,
        GPIO.IN,
        pull_up_down=GPIO.PUD_UP
    )

    # Configure SPI
    spi.open(0, 0)
    spi.max_speed_hz = 500_000
    spi.mode = 0

    initialize()
    display_letters()

    print("Dot matrix intensity control started.")
    print("GPIO 25: Increase brightness")
    print("GPIO 23: Decrease brightness")
    print(f"Initial intensity: {intensity}/15")
    print("Press Ctrl+C to stop.")

    previous_23 = GPIO.HIGH
    previous_25 = GPIO.HIGH

    last_press_23 = 0
    last_press_25 = 0

    debounce_time = 0.2

    while True:

        current_23 = GPIO.input(SWITCH_DECREASE)
        current_25 = GPIO.input(SWITCH_INCREASE)

        now = time.monotonic()

        # GPIO 25: Increase brightness
        if previous_25 == GPIO.HIGH and current_25 == GPIO.LOW:

            if now - last_press_25 >= debounce_time:

                change_intensity(intensity + 1)
                last_press_25 = now

        # GPIO 23: Decrease brightness
        if previous_23 == GPIO.HIGH and current_23 == GPIO.LOW:

            if now - last_press_23 >= debounce_time:

                change_intensity(intensity - 1)
                last_press_23 = now

        previous_23 = current_23
        previous_25 = current_25

        time.sleep(0.02)


except KeyboardInterrupt:

    print("\nProgram stopped.")


finally:

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x00)

    if spi.opened:
        spi.close()

    GPIO.cleanup()

    print("GPIO and SPI resources released.")

