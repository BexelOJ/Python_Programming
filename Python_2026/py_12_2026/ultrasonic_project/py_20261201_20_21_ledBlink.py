
from gpiozero import LED
from time import sleep

LED_1_PIN = 20
LED_2_PIN = 21

led1 = LED(LED_1_PIN)
led2 = LED(LED_2_PIN)

print("LED blink test started")
print("Press Ctrl+C to stop")

try:
    while True:
        led1.on()
        led2.off()
        print("LED 1 ON | LED 2 OFF")
        sleep(1)

        led1.off()
        led2.on()
        print("LED 1 OFF | LED 2 ON")
        sleep(1)

except KeyboardInterrupt:
    print("\nLED test stopped")

finally:
    led1.off()
    led2.off()
    led1.close()
    led2.close()
