
import RPi.GPIO as GPIO
import time

SWITCH_1 = 23
SWITCH_2 = 25

GPIO.setmode(GPIO.BCM)

GPIO.setup(SWITCH_1, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(SWITCH_2, GPIO.IN, pull_up_down=GPIO.PUD_UP)

try:
    print("Monitoring switches. Press Ctrl+C to stop.")

    previous_1 = GPIO.HIGH
    previous_2 = GPIO.HIGH

    while True:

        current_1 = GPIO.input(SWITCH_1)
        current_2 = GPIO.input(SWITCH_2)

        if previous_1 == GPIO.HIGH and current_1 == GPIO.LOW:
            print("Pin 23 is pressed")

        if previous_2 == GPIO.HIGH and current_2 == GPIO.LOW:
            print("Pin 25 is pressed")

        previous_1 = current_1
        previous_2 = current_2

        time.sleep(0.05)

except KeyboardInterrupt:
    print("\nProgram stopped.")

finally:
    GPIO.cleanup()

