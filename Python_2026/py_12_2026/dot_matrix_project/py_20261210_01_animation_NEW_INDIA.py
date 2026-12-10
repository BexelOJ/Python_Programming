
import spidev
import time

NUM_DEVICES = 4

# --------------------------------------------------
# Font definitions (5 columns x 7 rows)
# --------------------------------------------------

FONT = {
    "N": [0x7F, 0x02, 0x04, 0x08, 0x7F],
    "E": [0x7F, 0x49, 0x49, 0x49, 0x41],
    "W": [0x7F, 0x40, 0x30, 0x40, 0x7F],
    "I": [0x00, 0x41, 0x7F, 0x41, 0x00],
    "D": [0x7F, 0x41, 0x41, 0x22, 0x1C],
    "A": [0x7E, 0x09, 0x09, 0x09, 0x7E],
    " ": [0x00, 0x00, 0x00, 0x00, 0x00],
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
# Convert text into columns
# --------------------------------------------------

def text_to_columns(message):

    columns = []

    for character in message:

        pattern = FONT.get(character.upper(), FONT[" "])

        # Reverse columns for correct display orientation
        for col in reversed(pattern):
            columns.append(col)

        # One-column gap between characters
        columns.append(0)

    return columns


# --------------------------------------------------
# Display 32 columns on four modules
# --------------------------------------------------


def display_frame(columns):

    for row in range(8):

        values = []

        for device in range(NUM_DEVICES):

            bits = 0

            for col in range(8):

                column_index = device * 8 + col

                if column_index < len(columns):

                    if columns[column_index] & (1 << row):
                        bits |= (1 << col)

            values.append(bits)

        write_row(row + 1, values)


# --------------------------------------------------
# Scrolling animation
# --------------------------------------------------

def scroll_text(message):

    columns = text_to_columns(message)

    # Blank space before and after the message
    animation = [0] * 32 + columns + [0] * 32

    for position in range(len(animation) - 31):

        frame = animation[position:position + 32]

        display_frame(frame)

        time.sleep(0.08)


# --------------------------------------------------
# Main program
# --------------------------------------------------

try:

    spi.open(0, 0)

    spi.max_speed_hz = 500_000
    spi.mode = 0

    initialize()

    print("NEW INDIA animation started.")
    print("Press Ctrl+C to stop.")

    while True:

        scroll_text("NEW INDIA")

        time.sleep(0.5)


except KeyboardInterrupt:

    print("\nAnimation stopped.")


finally:

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x00)

    spi.close()

