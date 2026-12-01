
import spidev
import time

spi = spidev.SpiDev()

def send_all(register, data):
    spi.xfer2([register, data] * 4)

try:
    spi.open(0, 0)
    spi.max_speed_hz = 100_000
    spi.mode = 0

    # Disable shutdown mode
    send_all(0x0C, 0x01)

    # Disable BCD decoding
    send_all(0x09, 0x00)

    # Enable all eight rows
    send_all(0x0B, 0x07)

    # Set brightness
    send_all(0x0A, 0x01)

    # Clear display-test mode
    send_all(0x0F, 0x00)

    # Clear every row
    for row in range(1, 9):
        send_all(row, 0x00)

    print("All registers configured.")
    print("Display should now be blank.")

    time.sleep(5)

    # Enable display-test mode
    send_all(0x0F, 0x01)

    print("Display test ON.")
    time.sleep(5)

    # Disable display-test mode
    send_all(0x0F, 0x00)

    print("Display test OFF.")
    time.sleep(5)

finally:
    spi.close()
