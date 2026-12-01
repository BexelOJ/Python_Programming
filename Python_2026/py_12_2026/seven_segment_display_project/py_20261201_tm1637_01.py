import tm1637
import time

CLK = 18  # BCM GPIO18, physical pin 12
DIO = 24  # BCM GPIO24, physical pin 18

display = tm1637.TM1637(clk=CLK, dio=DIO)

try:
    display.brightness(4)
    display.show("1234")

    print("1234 displayed successfully")
    print("Press Ctrl+C to stop")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("\nStopped")

finally:
    display.write([0, 0, 0, 0])
