
import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

COLLISION = 17
SERVO = 23

GPIO.setup(COLLISION, GPIO.IN)
GPIO.setup(SERVO, GPIO.OUT)

PWM_SERVO = GPIO.PWM(SERVO, 50)
PWM_SERVO.start(7.5)  

lid_open = False

def angle_to_duty(angle):
    return 7.5 + (angle * (2.5 / 180.0))

def open_lid():
    global lid_open
    PWM_SERVO.ChangeDutyCycle(5)   
    time.sleep(1)
    PWM_SERVO.ChangeDutyCycle(0)
    lid_open = True

def close_lid():
    global lid_open
    PWM_SERVO.ChangeDutyCycle(7.5)
    time.sleep(1)
    PWM_SERVO.ChangeDutyCycle(0)
    lid_open = False

def update_lid_state():
    global lid_open

    if GPIO.input(COLLISION) == 0:  
        if not lid_open:
            open_lid()
        else:
            close_lid()

def is_lid_open() -> bool:
    return lid_open
