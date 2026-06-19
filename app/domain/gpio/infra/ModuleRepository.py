from app.domain.gpio.domain.LightModule import LightModule


class ModuleRepository:
    def __init__(self):
        self.modules = {
            1: LightModule(1, 17),
            2: LightModule(2, 18),
            3: LightModule(3, 22),
        }
    def toggle(self, module_number):
        module = self.modules.get(module_number)
        print(module)
        if module.getStatus():
            module.turn_off()
            return self.modules.get(module_number)

        module.turn_on()
        return self.modules.get(module_number)

    def get_module_state(self, module_number):
        return self.modules[module_number]