
import time
import gpiozero
import tm1637

# --------------------------------------------------
# GPIO pin configuration (BCM numbering)
# --------------------------------------------------

TRIG = 20
ECHO = 21

CLK = 18
DIO = 24

# --------------------------------------------------
# Seven-segment character definitions
# --------------------------------------------------

SEGMENTS = {
    '0': 0x3F,
    '1': 0x06,
    '2': 0x5B,
    '3': 0x4F,
    '4': 0x66,
    '5': 0x6D,
    '6': 0x7D,
    '7': 0x07,
    '8': 0x7F,
    '9': 0x6F,
    ' ': 0x00,
    'C': 0x39
}

# --------------------------------------------------
# Initialize ultrasonic sensor
# --------------------------------------------------

sensor = gpiozero.DistanceSensor(
    echo=ECHO,
    trigger=TRIG,
    max_distance=2.0,
    queue_len=1
)

# --------------------------------------------------
# Initialize TM1637 display
# --------------------------------------------------

display = tm1637.TM1637(
    clk=CLK,
    dio=DIO
)

display.brightness(4)

# --------------------------------------------------
# Main program
# --------------------------------------------------

try:
    print("Ultrasonic distance measurement started.")

    while True:

        # Distance in metres
        distance = sensor.distance

        # Convert metres to centimetres
        distance_cm = int(round(distance * 100))

        # Display distance (maximum 200 cm)
        distance_cm = min(distance_cm, 200)

        if distance_cm < 100:
            display_text = f"{distance_cm:2d} C"
        else:
            display_text = f"{distance_cm:3d}C"

        # Send four characters to TM1637
        display.write([
            SEGMENTS[char] for char in display_text
        ])

        print(f"Distance: {distance_cm} cm")

        time.sleep(0.2)

except KeyboardInterrupt:
    print("\nProgram stopped.")

finally:
    display.write([0, 0, 0, 0])
    sensor.close()
    print("Display cleared. GPIO resources released.")

