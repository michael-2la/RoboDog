from XRPLib.servo import Servo
import time
from machine import Pin, PWM


# available variables from defaults: left_motor, right_motor, drivetrain,
#      imu, rangefinder, reflectance, servo_one, board, webserver
# Write your code Here

try:
    from XRPLib.defaults import *
except OSError:
    # Import only what works
    from XRPLib.servo import Servo
    print("IMU not available, continuing with servos only")
    

# pin mappings for 4 additional servos
servo5_pin = 2
servo6_pin = 33
servo7_pin = 4
servo8_pin = 3
servo9_pin = 38
servo10_pin = 39
servo11_pin = 43
servo12_pin = 24

# direct servo connections
servo1 = Servo.get_default_servo(1)
servo2 = Servo.get_default_servo(2)
servo3 = Servo.get_default_servo(3)
servo4 = Servo.get_default_servo(4)

# additional 4 servos via GPIO
servo5 = PWM(Pin(servo5_pin))
servo6 = PWM(Pin(servo6_pin))
servo7 = PWM(Pin(servo7_pin))
servo8 = PWM(Pin(servo8_pin))
servo9 = PWM(Pin(servo9_pin))
servo10 = PWM(Pin(servo10_pin))
servo11 = PWM(Pin(servo11_pin))
servo12 = PWM(Pin(servo12_pin))


servo5.freq(50)
servo6.freq(50)
servo7.freq(50)
servo8.freq(50)
servo9.freq(50)
servo10.freq(50)
servo11.freq(50)
servo12.freq(50)

def set_servo_angle(servo, angle):
    # Convert angle 0-180 to duty cycle
    min_duty = 1640
    max_duty = 8190
    duty = int(min_duty + (angle / 180.0) * (max_duty - min_duty))
    servo.duty_u16(duty)

def stop_servo(servo):
    servo.duty_u16(0)

# Example usage
try:
    print("Moving servos to center")
    while True:
        # Sweep from 0 to 180
        for angle in range(0, 181, 5):
            # XRP board servos (1-4)
            servo1.set_angle(angle)
            servo2.set_angle(angle)
            servo3.set_angle(angle)
            servo4.set_angle(angle)
            
            # PWM servos (5-8)
            set_servo_angle(servo5, angle)
            set_servo_angle(servo6, angle)
            set_servo_angle(servo7, angle)
            set_servo_angle(servo8, angle)
            set_servo_angle(servo9, angle)
            set_servo_angle(servo10, angle)
            set_servo_angle(servo11, angle)
            set_servo_angle(servo12, angle)
            
            time.sleep(0.02)  # Adjust speed here (smaller = faster)
        
        # Sweep from 180 back to 0
        for angle in range(180, -1, -5):
            # XRP board servos (1-4)
            servo1.set_angle(angle)
            servo2.set_angle(angle)
            servo3.set_angle(angle)
            servo4.set_angle(angle)
            
            # PWM servos (5-8)
            set_servo_angle(servo5, angle)
            set_servo_angle(servo6, angle)
            set_servo_angle(servo7, angle)
            set_servo_angle(servo8, angle)
            set_servo_angle(servo9, angle)
            set_servo_angle(servo10, angle)
            set_servo_angle(servo11, angle)
            set_servo_angle(servo12, angle)
            
            time.sleep(0.02)
    
except KeyboardInterrupt:
    print("Stopping servos")
    stop_servo(servo5)
    stop_servo(servo6)
    stop_servo(servo7)
    stop_servo(servo8)
    stop_servo(servo1)
    stop_servo(servo2)
    stop_servo(servo3)
    stop_servo(servo4)













