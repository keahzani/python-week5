# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"


# Derived class (inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        # Call parent constructor
        super().__init__(brand, model)
        self.os = os
        self.storage = storage
    
    def install_app(self, app_name):
        print(f"📱 Installing {app_name} on {self.device_info()}...")
    
    def device_info(self):
        # Polymorphism: override parent method
        return f"{self.brand} {self.model} running {self.os} with {self.storage}GB storage"


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", "Android", 256)
phone2 = Smartphone("Apple", "iPhone 15", "iOS", 512)

print(phone1.device_info())
phone1.install_app("WhatsApp")

print(phone2.device_info())
phone2.install_app("Instagram")
