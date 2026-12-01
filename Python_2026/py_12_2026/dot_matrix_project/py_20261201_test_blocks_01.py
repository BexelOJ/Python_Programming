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
    write_all(0x0C, 0x00)  # Shutdown
    write_all(0x0F, 0x00)  # Display test off
    write_all(0x09, 0x00)  # No decode
    write_all(0x0B, 0x07)  # Scan all 8 rows
    write_all(0x0A, 0x03)  # Brightness

    for row in range(1, 9):
        write_all(row, 0x00)

    write_all(0x0C, 0x01)  # Normal operation

    # Illuminate only D1
    for row in range(8):
        values = [0xFF, 0x00, 0x00, 0x00]
        write_row(row + 1, values)

    print("D1 test: Ctrl+C to stop")
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    pass

finally:
    for row in range(1, 9):
        write_all(row, 0x00)
    write_all(0x0C, 0x00)
    spi.close()
