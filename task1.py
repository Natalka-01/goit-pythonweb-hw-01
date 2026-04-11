from abc import ABC, abstractmethod

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Абстрактний базовий клас для транспортних засобів
class Vehicle(ABC):
    def __init__(self, make: str, model: str, spec: str) -> None:
        self.make = make
        self.model = model
        self.spec = spec

    @abstractmethod
    def start_engine(self) -> None:
        pass

# Конкретні класи транспортних засобів
class Car(Vehicle):
    def start_engine(self) -> None:
        logger.info(f"{self.make} {self.model} ({self.spec}): Двигун запущено")

class Motorcycle(Vehicle):
    def start_engine(self) -> None:
        logger.info(f"{self.make} {self.model} ({self.spec}): Мотор заведено")

# Абстрактна фабрика
class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make: str, model: str) -> Car:
        pass

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        pass

# Реалізація фабрик для регіонів
class USVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Car:
        return Car(make, model, "US Spec")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, model, "US Spec")

class EUVehicleFactory(VehicleFactory):
    def create_car(self, make: str, model: str) -> Car:
        return Car(make, model, "EU Spec")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, model, "EU Spec")

# Використання
def produce_vehicles(factory: VehicleFactory) -> None:
    car = factory.create_car("Ford", "Mustang")
    bike = factory.create_motorcycle("Harley-Davidson", "Sportster")
    
    car.start_engine()
    bike.start_engine()

logger.info("*******Виробництво для США *******")
produce_vehicles(USVehicleFactory())

logger.info("\n*******Виробництво для ЄС *******")
produce_vehicles(EUVehicleFactory())