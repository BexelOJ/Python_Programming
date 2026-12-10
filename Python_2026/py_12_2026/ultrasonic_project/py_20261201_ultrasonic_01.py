
from gpiozero import DistanceSensor
from time import sleep

TRIG_PIN = 20
ECHO_PIN = 21

sensor = DistanceSensor(
    echo=ECHO_PIN,
    trigger=TRIG_PIN,
    max_distance=2.0,
    threshold_distance=0.3
)

print("HC-SR04 Ultrasonic Sensor Started")
print("Measuring distance...")
print("Press Ctrl+C to stop")

try:
    while True:
        distance_cm = sensor.distance * 100

        print(f"Distance: {distance_cm:.2f} cm")

        sleep(1)

except KeyboardInterrupt:
    print("\nUltrasonic test stopped")

finally:
    sensor.close()
