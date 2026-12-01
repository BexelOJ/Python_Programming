import spidev
import time

spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 500_000
spi.mode = 0

NUM_DEVICES = 4

def write_all(register, data):
    spi.xfer2([register, data] * NUM_DEVICES)

def write_row(register, values):
    command = []
    for value in values:
        command.extend([register, value])
    spi.xfer2(command)

try:
    write_all(0x0C, 0x00)
    write_all(0x0F, 0x00)
    write_all(0x09, 0x00)
    write_all(0x0B, 0x07)
    write_all(0x0A, 0x03)

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x01)

    # H pattern on D1 only
    pattern = [
        0b10000001,
        0b10000001,
        0b10000001,
        0b11111111,
        0b10000001,
        0b10000001,
        0b10000001,
        0b00000000
    ]

    for row, data in enumerate(pattern, start=1):
        write_row(row, [data, 0x00, 0x00, 0x00])

    print("H displayed on D1. Press Ctrl+C to stop.")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    pass

finally:
    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x00)
    spi.close()
