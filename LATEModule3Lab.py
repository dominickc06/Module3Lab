
class Vehicle:

    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type



class Automobile(Vehicle):

    def __init__(self, vehicle_type, year, make, model, doors, roof):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof



def main():
    print("Please provide some information about your car:\n")

    
    vehicle_type = "car"

    year = input("Year: ")
    make = input("Make: ")
    model = input("Model: ")
    doors = input("Number of doors (2 or 4): ")
    roof = input("Type of roof: ")

    
    car = Automobile(vehicle_type, year, make, model, doors, roof)

    print("\nThis is the information you entered:")
    print(f"  Vehicle type: {car.vehicle_type}")
    print(f"  Year: {car.year}")
    print(f"  Make: {car.make}")
    print(f"  Model: {car.model}")
    print(f"  Number of doors: {car.doors}")
    print(f"  Type of roof: {car.roof}")


if __name__ == "__main__":
    main()