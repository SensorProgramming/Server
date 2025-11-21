import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

DOUT = 5   
SCK = 6    

GPIO.setup(SCK, GPIO.OUT)
GPIO.setup(DOUT, GPIO.IN)

def _read_raw() -> int:
    while GPIO.input(DOUT) == 1:
        time.sleep(0.001)

    value = 0

    for _ in range(24):
        GPIO.output(SCK, True)
        value = (value << 1) | GPIO.input(DOUT)
        GPIO.output(SCK, False)

    GPIO.output(SCK, True)
    GPIO.output(SCK, False)

    if value & 0x800000:
        value -= 1 << 24

    return value


def _read_average(times: int = 10) -> float:
    total = 0
    for _ in range(times):
        total += _read_raw()
    return total / times


print("[로드셀] 영점(tare) 설정 중... 아무것도 올리지 마세요.")
time.sleep(1.0)
_OFFSET = _read_average(20)
print(f"[로드셀] Tare 완료, offset = {_OFFSET}")

SCALE = 1.0  


def get_weight_kg() -> float:
    """로드셀 무게(kg 기준, SCALE은 추후 보정)"""
    raw = _read_average(5)
    weight = (raw - _OFFSET) / SCALE

    return round(weight, 2)
