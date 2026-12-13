
class Vehicle:
    def __init__(self, vehicle_number, rent_per_day):
        self.__vehicle_number = vehicle_number
        self.rent_per_day = rent_per_day

    def get_vehicle_number(self):
        return self.__vehicle_number

    def calculate_rent(self, days):
        total = self.rent_per_day * days
        return total

    def display_details(self):
        print("Vehicle Number:", self.get_vehicle_number())
        print("Rent Per Day:", self.rent_per_day)


class Car(Vehicle):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats):
        super().__init__(vehicle_number, rent_per_day)
        self.number_of_seats = number_of_seats

    def display_details(self):
        print("Vehicle Number:", self.get_vehicle_number())
        print("Rent Per Day:", self.rent_per_day)
        print("Number of Seats:", self.number_of_seats)


class ElectricCar(Car):
    def __init__(self, vehicle_number, rent_per_day, number_of_seats, battery_capacity):
        super().__init__(vehicle_number, rent_per_day, number_of_seats)
        self.battery_capacity = battery_capacity

    def display_details(self):
        print("Vehicle Number:", self.get_vehicle_number())
        print("Rent Per Day:", self.rent_per_day)
        print("Number of Seats:", self.number_of_seats)
        print("Battery Capacity:", self.battery_capacity, "kWh")


vehicle_number = input("Enter Vehicle Number: ")
rent_per_day = float(input("Enter Rent Per Day: "))
number_of_seats = int(input("Enter Number of Seats: "))
battery_capacity = float(input("Enter Battery Capacity: "))


e1 = ElectricCar(vehicle_number, rent_per_day, number_of_seats, battery_capacity)

print("\n--- Electric Car Details ---")
e1.display_details()


days = int(input("\nEnter Number of Rental Days: "))

total_rent = e1.calculate_rent(days)

print("Total Rental Cost:", total_rent)
