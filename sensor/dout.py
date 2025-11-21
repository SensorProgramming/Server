import RPi.GPIO as GPIO
import time

DOUT = 5

GPIO.setmode(GPIO.BCM)
GPIO.setup(DOUT, GPIO.IN)

try:
    while True:
        print(GPIO.input(DOUT))  
        time.sleep(0.1)
except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()
