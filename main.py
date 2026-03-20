class Car:
    def __init__(self, brand):
        self.brand = brand
        self.fuel = 100
        self.mileage = 0

    def drive(self, amount):
        if self.fuel >= amount:
            self.fuel -= amount
            self.mileage += (amount * 2)
            return True
        return False

    def refuel(self):
        self.fuel = 100
        print(f">> [SYSTEM] {self.brand} tank is now full.")


class Person:
    def __init__(self, name, car_object):
        self.name = name
        self.happiness = 50
        self.car = car_object

    def info(self):
        print(f"\n--- {self.name.upper()}'S LOG ---")
        print(f"Happiness: {self.happiness}/100")
        print(f"Car: {self.car.brand} | Fuel: {self.car.fuel}% | Odometer: {self.car.mileage}km")

    def work(self):
        print(f">> {self.name} is commuting to work...")
        if self.car.drive(15):
            self.happiness -= 10
            print(">> Work finished. Earned money but lost happiness.")
        else:
            print(">> ERROR: Not enough fuel to reach the office!")

    def road_trip(self):
        print(f">> {self.name} is hitting the highway for fun!")
        if self.car.drive(40):
            self.happiness = min(100, self.happiness + 30)
            print(">> That was a great drive! Happiness boosted.")
        else:
            print(">> ERROR: Tank too low for a road trip!")

my_car = Car("Ford")
me = Person("Carl", my_car)

while True:
    me.info()
    print("\n[1] Drive to Work (Small Fuel)")
    print("[2] Go on Road Trip (Large Fuel/High Happiness)")
    print("[3] Visit Gas Station")
    print("[4] Exit")

    choice = input("Select Action: ")

    if choice == "1":
        me.work()
    elif choice == "2":
        me.road_trip()
    elif choice == "3":
        my_car.refuel()
    elif choice == "4":
        print("Shutting down")
        break
    else:
        print("Invalid input.")