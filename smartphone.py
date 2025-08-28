class Smartphone:
    def __init__(self, brand, model, operating_system):
        self.brand = brand
        self.model = model
        self.operating_system = operating_system
        self.is_powered_on = False

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, OS: {self.operating_system}")

    def power_on(self):
        if not self.is_powered_on:
            print(f"{self.brand} {self.model} is powering on...")
            self.is_powered_on = True
        else:
            print(f"{self.brand} {self.model} is already powered on.")

    def power_off(self):
        if self.is_powered_on:
            print(f"{self.brand} {self.model} is powering off...")
            self.is_powered_on = False
        else:
            print(f"{self.brand} {self.model} is already powered off.")


# Subclass for Android phones
class AndroidSmartphone(Smartphone):
    def __init__(self, brand, model, operating_system, android_version):
        super().__init__(brand, model, operating_system)
        self.android_version = android_version

    def display_info(self):
        super().display_info()
        print(f"Android Version: {self.android_version}")


# Example usage
generic_phone = Smartphone("Generic", "Model X", "Unknown OS")
generic_phone.display_info()
generic_phone.power_on()
generic_phone.power_off()

print()  # just spacing

android_phone = AndroidSmartphone("Samsung", "Galaxy S21", "Android", "12")
android_phone.display_info()
android_phone.power_on()
