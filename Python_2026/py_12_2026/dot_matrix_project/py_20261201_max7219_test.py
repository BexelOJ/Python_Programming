
import spidev
import time

SPI_BUS = 0
SPI_DEVICE = 0
SPI_SPEED = 500_000

NUM_DEVICES = 4

# MAX7219 registers
DECODE_MODE = 0x09
INTENSITY = 0x0A
SCAN_LIMIT = 0x0B
SHUTDOWN = 0x0C
DISPLAY_TEST = 0x0F


def write_all(register, data):
    # One 16-bit command for each controller
    command = [register, data] * NUM_DEVICES
    spi.xfer2(command)


spi = spidev.SpiDev()

try:
    spi.open(SPI_BUS, SPI_DEVICE)
    spi.max_speed_hz = SPI_SPEED
    spi.mode = 0

    print("Initializing four MAX7219 controllers...")

    write_all(SHUTDOWN, 0x00)
    write_all(DECODE_MODE, 0x00)
    write_all(SCAN_LIMIT, 0x07)
    write_all(INTENSITY, 0x05)

    # Enable display-test mode
    write_all(DISPLAY_TEST, 0x01)

    print("DISPLAY TEST ACTIVE")
    print("All LEDs should illuminate.")

    time.sleep(5)

    # Disable display-test mode
    write_all(DISPLAY_TEST, 0x00)

    # Clear all display rows
    for row in range(8):
        write_all(row + 1, 0x00)

    # Normal operation
    write_all(SHUTDOWN, 0x01)

    # Single LED test
    write_all(0x01, 0x01)

    print("Single LED test active.")
    print("Press Ctrl+C to stop.")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\nTest stopped.")

finally:
    try:
        write_all(DISPLAY_TEST, 0x00)
        for row in range(1, 9):
            write_all(row, 0x00)
        write_all(SHUTDOWN, 0x00)
        spi.close()
    except Exception:
        pass

