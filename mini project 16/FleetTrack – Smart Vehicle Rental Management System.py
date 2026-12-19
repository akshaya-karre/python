from abc import ABC, abstractmethod


# Parent class
class Vehicle(ABC):

    def __init__(self, vehicle_id, brand, model, rate):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.rate = rate
        self.__available = True
        self.__customer = None

    # Encapsulation: getter
    @property
    def available(self):
        return self.__available

    @property
    def customer(self):
        return self.__customer

    # Abstract method
    @abstractmethod
    def calculate_rent(self, days):
        pass

    # Rent vehicle
    def rent(self, customer, days):

        if not self.__available:
            print("Vehicle is already rented.")
            return

        if not customer.strip() or days <= 0:
            print("Enter a valid customer and rental period.")
            return

        total = self.calculate_rent(days)

        self.__available = False
        self.__customer = customer

        print("\nRental successful!")
        print("Customer:", customer)
        print("Vehicle:", self.brand, self.model)
        print("Rental days:", days)
        print("Total charge: Rs.", total)

    # Return vehicle
    def return_vehicle(self):

        if self.__available:
            print("This vehicle is already available.")
            return

        print("Vehicle returned by:", self.__customer)

        self.__available = True
        self.__customer = None

    def display(self):

        status = "Available" if self.__available else "Rented"

        print(
            self.vehicle_id,
            "|", self.brand,
            "|", self.model,
            "|", status
        )


# Child class: Car
class Car(Vehicle):

    def __init__(self, vehicle_id, brand, model, rate, seats):
        super().__init__(vehicle_id, brand, model, rate)
        self.seats = seats

    def calculate_rent(self, days):
        return self.rate * days


# Child class: Bike
class Bike(Vehicle):

    def __init__(self, vehicle_id, brand, model, rate, engine_cc):
        super().__init__(vehicle_id, brand, model, rate)
        self.engine_cc = engine_cc

    def calculate_rent(self, days):
        return self.rate * days


# Child class: Truck
class Truck(Vehicle):

    def __init__(self, vehicle_id, brand, model, rate, capacity):
        super().__init__(vehicle_id, brand, model, rate)
        self.capacity = capacity

    def calculate_rent(self, days):
        # Truck rental includes a 10% service charge
        return round(self.rate * days * 1.10, 2)


# Fleet management class
class FleetManager:

    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):

        for existing in self.vehicles:

            if existing.vehicle_id.lower() == vehicle.vehicle_id.lower():
                print("Vehicle ID already exists.")
                return

        self.vehicles.append(vehicle)
        print("Vehicle registered successfully!")

    def find_vehicle(self, vehicle_id):

        for vehicle in self.vehicles:

            if vehicle.vehicle_id.lower() == vehicle_id.lower():
                return vehicle

        return None

    def display_vehicles(self):

        if not self.vehicles:
            print("No vehicles registered.")
            return

        print("\n===== VEHICLE FLEET =====")

        for vehicle in self.vehicles:
            vehicle.display()

    def rent_vehicle(self, vehicle_id, customer, days):

        vehicle = self.find_vehicle(vehicle_id)

        if vehicle is None:
            print("Vehicle not found.")
            return

        vehicle.rent(customer, days)

    def return_vehicle(self, vehicle_id):

        vehicle = self.find_vehicle(vehicle_id)

        if vehicle is None:
            print("Vehicle not found.")
            return

        vehicle.return_vehicle()

    def show_available(self):

        available = [
            vehicle for vehicle in self.vehicles
            if vehicle.available
        ]

        if not available:
            print("No vehicles currently available.")
            return

        print("\n===== AVAILABLE VEHICLES =====")

        for vehicle in available:
            vehicle.display()


# Main program
def main():

    fleet = FleetManager()

    # Sample vehicles
    fleet.add_vehicle(
        Car("C101", "Toyota", "Innova", 2000, 7)
    )

    fleet.add_vehicle(
        Bike("B101", "Honda", "Shine", 500, 125)
    )

    fleet.add_vehicle(
        Truck("T101", "Tata", "Ace", 3000, 2)
    )

    while True:

        print("\n===== SMART FLEET MANAGER =====")
        print("1. Display all vehicles")
        print("2. Display available vehicles")
        print("3. Rent a vehicle")
        print("4. Return a vehicle")
        print("5. Search vehicle")
        print("6. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":

            fleet.display_vehicles()

        elif choice == "2":

            fleet.show_available()

        elif choice == "3":

            vehicle_id = input("Vehicle ID: ").strip()
            customer = input("Customer name: ").strip()

            try:
                days = int(input("Rental days: "))

                fleet.rent_vehicle(
                    vehicle_id, customer, days
                )

            except ValueError:
                print("Rental days must be a whole number.")

        elif choice == "4":

            vehicle_id = input("Vehicle ID: ").strip()
            fleet.return_vehicle(vehicle_id)

        elif choice == "5":

            vehicle_id = input("Vehicle ID: ").strip()
            vehicle = fleet.find_vehicle(vehicle_id)

            if vehicle:
                vehicle.display()
            else:
                print("Vehicle not found.")

        elif choice == "6":

            print("Fleet management system closed.")
            break

        else:
            print("Choose a number from 1 to 6.")


if __name__ == "__main__":
    main()