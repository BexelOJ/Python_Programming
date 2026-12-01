import tm1637
import time

CLK = 18
DIO = 24

display = tm1637.TM1637(clk=CLK, dio=DIO)

try:
    display.brightness(4)

    # H E L O
    display.write([
        0x76,  # H
        0x79,  # E
        0x38,  # L
        0x3F   # O
    ])

    print("HELO displayed. Press Ctrl+C to stop.")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopped.")

finally:
    display.write([0, 0, 0, 0])
