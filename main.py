class Phone:
    def __init__(self, model, battery):
        self.model = model
        self.__battery = battery

    @property
    def battery(self):
        return self.__battery


    @battery.setter
    def battery(self, new_battery):
        self.__battery = new_battery


p1 = Phone('iPho9ne 15', 90)

res = p1.battery
print(res)

p1.battery = 100
print(p1.battery)
