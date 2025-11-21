import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)

LED_YELLOW = 20
LED_RED = 21

GPIO.setup(LED_YELLOW, GPIO.OUT)
GPIO.setup(LED_RED, GPIO.OUT)

try:
    while True:
        print("시작합니다.")
        GPIO.output(LED_YELLOW, GPIO.HIGH)
        GPIO.output(LED_RED, GPIO.HIGH)

        time.sleep(1)

        GPIO.output(LED_YELLOW, GPIO.LOW)
        GPIO.output(LED_RED, GPIO.LOW)

        time.sleep(1)

except KeyboardInterrupt:
    print("종료합니다.")

finally:
    GPIO.cleanup()
