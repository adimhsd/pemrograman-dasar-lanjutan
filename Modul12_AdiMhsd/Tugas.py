class Device:
    def power_on(self):
        print("Device is now on")

class Phone(Device):
    def make_call(self):
        print("Making a phone call")

class Computer(Device):
    def open_browser(self):
        print("Opening web browser")

class Smartphone(Phone, Computer):
    def power_off(self):
        print("Smartphone is now off")

# Buat objek smartphone dan panggil metode
smartphone = Smartphone()
smartphone.power_on()     # Mewarisi dari Device
smartphone.make_call()    # Mewarisi dari Phone
smartphone.open_browser() # Mewarisi dari Computer
smartphone.power_off()    # Milik Smartphone

# Menampilkan urutan resolusi metode (MRO)
print(Smartphone.mro())
