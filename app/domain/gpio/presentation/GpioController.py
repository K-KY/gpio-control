from fastapi import APIRouter, HTTPException
from gpiozero import LED

router = APIRouter(prefix="/gpio", tags=["gpio"])

GPIO_MAP = {
    1: 17,
    2: 18,
    3: 22,
}

led_objects = {}


def get_led(module_number: int):
    if module_number not in GPIO_MAP:
        raise HTTPException(status_code=404, detail="존재하지 않는 모듈입니다.")

    pin = GPIO_MAP[module_number]

    if module_number not in led_objects:
        led_objects[module_number] = LED(pin)

    return led_objects[module_number], pin


@router.post("/{module_number}/on")
def turn_on(module_number: int):
    led, pin = get_led(module_number)
    led.on()

    return {
        "id": module_number,
        "pin": pin,
        "status": True,
    }


@router.post("/{module_number}/off")
def turn_off(module_number: int):
    led, pin = get_led(module_number)
    led.off()

    return {
        "id": module_number,
        "pin": pin,
        "status": False,
    }


@router.post("/{module_number}/toggle")
def toggle(module_number: int):
    led, pin = get_led(module_number)

    if led.is_lit:
        led.off()
        status = False
    else:
        led.on()
        status = True

    return {
        "id": module_number,
        "pin": pin,
        "status": status,
    }


@router.get("/{module_number}")
def get_status(module_number: int):
    led, pin = get_led(module_number)

    return {
        "id": module_number,
        "pin": pin,
        "status": led.is_lit,
    }


@router.get("")
def get_all_status():
    result = []

    for module_number in GPIO_MAP.keys():
        led, pin = get_led(module_number)
        result.append({
            "id": module_number,
            "pin": pin,
            "status": led.is_lit,
        })

    return result