from gpiozero import DigitalInputDevice, DigitalOutputDevice
from time import sleep

# BCM GPIO pin assignments
row_pins = [4, 22, 27, 5]
col_pins = [6, 13, 19, 26]

keys = [
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D']
]

# Configure rows as outputs
rows = [
    DigitalOutputDevice(pin, initial_value=0)
    for pin in row_pins
]

# Configure columns as inputs with pull-down
cols = [
    DigitalInputDevice(pin, pull_up=False)
    for pin in col_pins
]

print("4x4 Keypad Test Started")
print("Press any key (Ctrl+C to exit)")

try:
    while True:
        for r, row in enumerate(rows):
            row.on()

            for c, col in enumerate(cols):
                if col.value:
                    print("Key pressed:", keys[r][c])
                    while col.value:
                        sleep(0.01)

            row.off()

        sleep(0.05)

except KeyboardInterrupt:
    print("\nKeypad test stopped")

finally:
    for device in rows + cols:
        device.close()
