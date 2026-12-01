
import spidev
import time

spi = spidev.SpiDev()

def write_all(register, data):
    spi.xfer2([register, data] * 4)

try:
    spi.open(0, 0)
    spi.max_speed_hz = 500_000
    spi.mode = 0

    # Force normal mode first
    write_all(0x0C, 0x00)

    # IMPORTANT: Disable display test
    write_all(0x0F, 0x00)

    # Configure MAX7219
    write_all(0x09, 0x00)
    write_all(0x0B, 0x07)
    write_all(0x0A, 0x03)

    # Clear all eight rows
    for row in range(1, 9):
        write_all(row, 0x00)

    # Enable normal operation
    write_all(0x0C, 0x01)

    print("Display reset completed.")

    # Alternating row pattern
    for row in range(1, 9):
        pattern = 0x55 if row % 2 else 0xAA
        write_all(row, pattern)

    print("Alternating pattern displayed.")

    time.sleep(10)

finally:
    try:
        write_all(0x0F, 0x00)

        for row in range(1, 9):
            write_all(row, 0x00)

        write_all(0x0C, 0x00)
        spi.close()
    except Exception:
        pass
