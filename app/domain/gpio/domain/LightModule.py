from pydantic.v1.dataclasses import dataclass


@dataclass
class LightModule:
    def __init__(self, module_id: int, pin: int):
        self._id = module_id
        self._pin = pin
        self._status = False

    def turn_off(self):
        if not self._status:
            return

        self._status = not self._status

    def turn_on(self):
        if self._status:
            return

        self._status = not self._status


    def getId(self):
        return self._id

    def getPin(self):
        return self._pin

    def getStatus(self):
        return self._status