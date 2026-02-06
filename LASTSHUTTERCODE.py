from machine import Pin, PWM
import time

# ---- Servo setup ----
SERVO_PIN = 1  # GP1
pwm = PWM(Pin(SERVO_PIN))
pwm.freq(50)

# ---- Constants ----
SHUTTER_ROTATION_TIME = 0.1875  # seconds (≈90° equivalent)

# ---- Servo control ----
def set_servo_speed(speed):
    """
    Continuous rotation servo control
    speed = 0   -> stop
    speed > 0  -> rotate CW
    speed < 0  -> rotate CCW
    """
    min_pulse = 1000
    max_pulse = 2000
    neutral = 1500

    # Clamp speed
    speed = max(-1, min(1, speed))

    if speed >= 0:
        pulse = neutral + int((max_pulse - neutral) * speed)
    else:
        pulse = neutral + int((neutral - min_pulse) * speed)

    duty = int(pulse / 20000 * 65535)
    pwm.duty_u16(duty)


# ---- Global shutter state ----
servo_is_open = True  # start uncovered (light ON)


# ---- Basic shutter control ----
def shutter_open(rotation_time=SHUTTER_ROTATION_TIME, speed=-1):
    global servo_is_open
    if servo_is_open:
        return
    set_servo_speed(speed)
    time.sleep(rotation_time)
    set_servo_speed(0)
    servo_is_open = True


def shutter_close(rotation_time=SHUTTER_ROTATION_TIME, speed=1):
    global servo_is_open
    if not servo_is_open:
        return
    set_servo_speed(speed)
    time.sleep(rotation_time)
    set_servo_speed(0)
    servo_is_open = False


# ---- Cycle 1: Dark-first (reversed) ----
def cycle_dark_first(duration, light_time, dark_time):
    global servo_is_open
    print("Starting DARK-FIRST cycle")

    # Ensure starting dark
    shutter_close()

    start_time = time.time()
    while time.time() - start_time < duration:
        # Dark period
        time.sleep(dark_time)

        # Light ON
        shutter_open()
        time.sleep(light_time)

        # Light OFF
        shutter_close()

        elapsed = int(time.time() - start_time)
        print(f"Elapsed: {elapsed}/{duration}s")

    print("Dark-first cycle complete")


# ---- Cycle 2: Normal (light-first) ----
def cycle_light_first(duration, light_time, dark_time):
    global servo_is_open
    print("Starting LIGHT-FIRST cycle")

    # Ensure starting light
    shutter_open()

    start_time = time.time()
    while time.time() - start_time < duration:
        # Light period
        time.sleep(light_time)

        # Light OFF
        shutter_close()
        time.sleep(dark_time)

        # Light ON
        shutter_open()

        elapsed = int(time.time() - start_time)
        print(f"Elapsed: {elapsed}/{duration}s")

    shutter_open()
    print("Light-first cycle complete")


# ---- Main program ----
print("Welcome to Solar Simulator")
print("Options:")
print("1 = DARK-FIRST cycle")
print("2 = LIGHT-FIRST cycle")
print("3 = EXIT")

while True:
    try:
        option = int(input("Enter option: "))

        if option == 1:
            duration = int(input("Total duration (s): "))
            light_time = int(input("Light time (s): "))
            dark_time = int(input("Dark time (s): "))
            cycle_dark_first(duration, light_time, dark_time)

        elif option == 2:
            duration = int(input("Total duration (s): "))
            light_time = int(input("Light time (s): "))
            dark_time = int(input("Dark time (s): "))
            cycle_light_first(duration, light_time, dark_time)

        elif option == 3:
            shutter_open()
            print("Exiting. Shutter opened safely.")
            break

        else:
            print("Invalid option. Choose 1, 2, or 3.")

    except Exception as e:
        print("Input error:", e)