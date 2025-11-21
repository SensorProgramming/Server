import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)

SERVO_PIN = 18
GPIO.setup(SERVO_PIN, GPIO.OUT)

servo = GPIO.PWM(SERVO_PIN, 50)
servo.start(7.5)
time.sleep(1)

try:
    for dc in range(25, 75):   
        servo.ChangeDutyCycle(dc / 10)
        print("DC:", dc/10)
        time.sleep(0.3)

    for dc in range(75, 125): 
        servo.ChangeDutyCycle(dc / 10)
        print("DC:", dc/10)
        time.sleep(0.3)

except KeyboardInterrupt:
    pass

finally:
    servo.stop()
    GPIO.cleanup()
