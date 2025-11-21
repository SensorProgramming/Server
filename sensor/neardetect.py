import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)

#
# 근접센서로 감지가 되면 
# 서보모터를 작동시켜 뚜껑의 개폐를 동작시키게 함
# 서보모터 부분은 아직 예시로 작성한 것
#

COLLISION = 17
SERVO = 23
flag = 0   

GPIO.setup(COLLISION, GPIO.IN)
GPIO.setup(SERVO, GPIO.OUT)

PWM_SERVO = GPIO.PWM(SERVO, 50)
PWM_SERVO.start(7.5)  

def angle_to_duty(angle):
    return 7.5 + (angle * (2.5 / 180.0))

try:
    while True:
        if GPIO.input(COLLISION) == 0:   
            if flag == 0:   
                print("감지됨: 뚜껑 열기")
                PWM_SERVO.ChangeDutyCycle(5)  
                time.sleep(1)
                PWM_SERVO.ChangeDutyCycle(0)   
                flag = 1

            elif flag == 1:  
                print("감지됨: 뚜껑 닫기")
                PWM_SERVO.ChangeDutyCycle(7.5)  
                time.sleep(1)
                PWM_SERVO.ChangeDutyCycle(0)
                flag = 0

        else:
            print("감지 없음")

        time.sleep(0.2)

except KeyboardInterrupt:
    print("프로세스 중지")

finally:
    PWM_SERVO.stop()
    GPIO.cleanup()
    print("GPIO cleaned up")
