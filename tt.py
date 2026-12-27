from datetime import datetime
import math

# Vehicle Parking Management System

parking_records = {}

RATE_PER_HOUR = 20
TOTAL_SLOTS = 15

# Get Date and Time
def get_datetime():
    while True:
        try:
            date = input("Enter Date (DD-MM-YYYY): ")
            time = input("Enter Time (HH:MM AM/PM): ")

            return datetime.strptime(
                date + " " + time,
                "%d-%m-%Y %I:%M %p"
            )

        except ValueError:
            print("Invalid date or time! Please try again.")
            
# Park Vehicle
def park_vehicle():

    if len(parking_records) >= TOTAL_SLOTS:
        print("\nParking is FULL!")
        return

    vehicle = input("\nEnter Vehicle Number: ").strip().upper()

    if not vehicle:
        print("Please enter vehicle number!")
        return

    if vehicle in parking_records:
        print("Vehicle is already parked!")
        return

    vehicle_type = input("Enter Vehicle Type (Car/Bike/Truck): ")

    entry_time = get_datetime()

    parking_records[vehicle] = {
        "type": vehicle_type,
        "entry": entry_time,
        "exit": None,
        "charge": 0,
        "status": "Parked"
    }

    print("\nVehicle Parked Successfully!")
    print("Vehicle Number:", vehicle)
    print("Vehicle Type:", vehicle_type)
    print("Entry Date:", entry_time.strftime("%d-%m-%Y"))
    print("Entry Time:", entry_time.strftime("%I:%M:%S %p"))


# Update Vehicle Details
def update_vehicle():

    vehicle = input("\nEnter Vehicle Number: ").strip().upper()

    if vehicle not in parking_records:
        print("Vehicle not found!")
        return

    if parking_records[vehicle]["status"] != "Parked":
        print("Vehicle has already exited!")
        return

    new_number = input("Enter Updated Vehicle Number: ").strip().upper()

    if not new_number:
        print("Vehicle number cannot be empty!")
        return

    if new_number != vehicle and new_number in parking_records:
        print("This vehicle number already exists!")
        return

    new_type = input("Enter Updated Vehicle Type: ")

    parking_records[new_number] = parking_records.pop(vehicle)

    parking_records[new_number]["type"] = new_type

    print("\nVehicle Details Updated Successfully!")


# Exit Vehicle
def exit_vehicle():
    vehicle = input("\nEnter Vehicle Number: ").strip().upper()

    if vehicle not in parking_records:
        print("Vehicle not found!")
        return

    record = parking_records[vehicle]

    if record["status"] == "Exited":
        print("Vehicle has already exited!")
        return

    exit_time =get_datetime()

    if exit_time < record["entry"]:
        print("Exit time cannot be earlier then entry time!")
        return

    difference = exit_time - record["entry"]

    total_minutes = math.ceil(
        difference.total_seconds() / 60
    )

    hours = math.ceil(total_minutes / 60)

    charge = hours * RATE_PER_HOUR

    record["exit"] = exit_time
    record["charge"] = charge
    record["status"] = "Exited"

    print("\n========== PARKING RECEIPT ==========")

    print("Vehicle Number:", vehicle)
    print("Vehicle Type:", record["type"])

    print("Entry Date & Time:",
          record["entry"].strftime("%d-%m-%Y %I:%M:%S %p"))

    print("Exit Date & Time:",
          exit_time.strftime("%d-%m-%Y %I:%M:%S %p"))

    print("Parking Duration:",
          difference)

    print("Parking Charge: Rs.", charge)

    print("Payment Status: PAID")

    print("=====================================")
    print("Thank You! Visit Again.")


# View Parking Details
def view_parking():

    print("\n========== PARKING DETAILS ==========")

    if not parking_records:
        print("No Parking Records Available")
        return

    for vehicle, record in parking_records.items():

        print("\nVehicle Number:", vehicle)
        print("Vehicle Type:", record["type"])
        print("Entry Time:",
              record["entry"].strftime("%d-%m-%Y %I:%M %p"))

        print("Status:", record["status"])

        if record["exit"]:
            print("Exit Time:",
                  record["exit"].strftime("%d-%m-%Y %I:%M %p"))
            print("Charge: Rs.", record["charge"])


# Available Parking Slots
def available_slots():

    occupied = sum(
        1 for record in parking_records.values()
        if record["status"] == "Parked"
    )

    print("\nTotal Parking Slots:", TOTAL_SLOTS)
    print("Occupied Slots:", occupied)
    print("Available Slots:", TOTAL_SLOTS - occupied)


# Main Menu
while True:

    print("\n================================")
    print(" VEHICLE PARKING MANAGEMENT")
    print("================================")

    print("1. Park Vehicle")
    print("2. Update Vehicle")
    print("3. Exit Vehicle")
    print("4. View Parking Details")
    print("5. Available Parking Slots")
    print("6. Exit Program")
    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        park_vehicle()

    elif choice == "2":
        update_vehicle()

    elif choice == "3":
        exit_vehicle()

    elif choice == "4":
        view_parking()

    elif choice == "5":
        available_slots()

    elif choice == "6":
        print("\nThank You for Using Parking Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")

