from app.domain.gpio.infra.ModuleRepository import ModuleRepository

modules = [False, False, False, False]

class GpioService:
    def __init__(self):
        self.repository = ModuleRepository()


    def toggle(self, module_number: int):
        return self.repository.toggle(module_number)

    def get_state(self, module_number: int):
        return self.repository.get_module_state(module_number)