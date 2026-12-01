
import RPi.GPIO as GPIO
import time

PIR_PIN = 9  # BCM GPIO9, physical pin 21

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

print("PIR sensor test started")
print("Waiting for motion...")

try:
    while True:
        motion = GPIO.input(PIR_PIN)

        if motion:
            print("Motion detected!")
        else:
            print("No motion")

        time.sleep(0.5)

except KeyboardInterrupt:
    print("\nPIR test stopped")

finally:
    GPIO.cleanup()
