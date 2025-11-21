from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from sensor.ultrasonic import get_distance_cm
from sensor.loadcell import get_weight_kg
from sensor.lid import is_lid_open

app = FastAPI(
    title="Smart Trashcan API",
    description="""
스마트 쓰레기통 센서 정보를 제공하는 API 입니다.

- 뚜껑 상태 (열림 / 닫힘)
- 쓰레기통 찼는지 여부 (부피 / 무게 기준)

""",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MAX_WEIGHT_KG = 0.8        
RED_DISTANCE_CM = 2.0     
YELLOW_DISTANCE_CM = 7.0   


@app.get(
    "/health",
    tags=["system"],
)
def health_check():
    return {"status": "ok"}


@app.get(
    "/lid/status",
    description="""
근접 센서/스위치를 이용해 쓰레기통 뚜껑이 열려 있는지 / 닫혀 있는지를 조회합니다.

- lid_open: true 이면 열림, false 이면 닫힘
- lid_state: OPEN 또는 CLOSED 문자열 상태
""",
    tags=["lid"],
)
def lid_status():
    lid_open = is_lid_open()
    return {
        "lid_open": lid_open,
        "lid_state": "OPEN" if lid_open else "CLOSED",
    }


@app.get(
    "/trash/fullness",
    summary="쓰레기통 꽉 참 여부 조회",
    description="""
초음파 센서(부피)와 로드셀 센서(무게)를 이용해 쓰레기통이 찼는지 여부 판단

판단 기준:
- RED_DISTANCE_CM (현재 2cm) 이하: 부피 기준 꽉 참
- YELLOW_DISTANCE_CM (현재 7cm) 이하: 부피 기준 거의 찬 상태
- MAX_WEIGHT_KG (현재 0.8kg) 이상: 무게 기준 꽉 참

응답 필드:
- is_full: 부피 또는 무게 기준 중 하나라도 초과하면 true
- case:
  - BOTH_FULL: 부피 + 무게 둘 다 초과
  - VOLUME_ONLY: 부피만 초과
  - WEIGHT_ONLY: 무게만 초과
  - NEAR_FULL: 거의 찼지만 기준 미만
  - OK: 여유 있음
- distance_cm: 초음파 센서로 측정한 쓰레기와 센서 사이 거리
- weight_kg: 로드셀로 측정한 현재 무게
""",
    tags=["trash"],
)
def trash_fullness():
    distance = get_distance_cm()
    weight = get_weight_kg()

    full_by_volume = distance <= RED_DISTANCE_CM
    near_full_by_volume = (RED_DISTANCE_CM < distance <= YELLOW_DISTANCE_CM)
    full_by_weight = weight >= MAX_WEIGHT_KG

    is_full = full_by_volume or full_by_weight

    if full_by_volume and full_by_weight:
        case = "BOTH_FULL"        # 부피 + 무게 둘 다 기준 초과
    elif full_by_volume:
        case = "VOLUME_ONLY"      # 부피만 초과
    elif full_by_weight:
        case = "WEIGHT_ONLY"      # 무게만 초과
    elif near_full_by_volume:
        case = "NEAR_FULL"        # 거의 찼음
    else:
        case = "OK"

    return {
        "is_full": is_full,
        "case": case,
        "full_by_volume": full_by_volume,
        "full_by_weight": full_by_weight,
        "near_full_by_volume": near_full_by_volume,
        "distance_cm": distance,
        "weight_kg": weight,
    }
