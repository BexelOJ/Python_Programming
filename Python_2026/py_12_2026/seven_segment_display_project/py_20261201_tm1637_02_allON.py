
import tm1637
import time

CLK = 18
DIO = 24

display = tm1637.TM1637(clk=CLK, dio=DIO)

display.brightness(7)

# All seven segments and decimal points ON
display.write([0xFF, 0xFF, 0xFF, 0xFF])

print("All segments ON")
print("Press Ctrl+C to stop")

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:
    display.write([0, 0, 0, 0])
    print("\nDisplay cleared")

