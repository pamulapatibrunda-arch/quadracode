import csv
import json
from functools import reduce

# TripTide - Travel Agency Booking & Itinerary Analytics System
# PES University | UE26CS151A - Python for Computational Problem Solving
# Run this file in Python IDLE. All data files are created in the same folder.

DESTINATION_FILE = "destinations.csv"
PACKAGE_FILE = "packages.csv"
CUSTOMER_FILE = "customers.csv"
BOOKING_FILE = "bookings.json"

destinations = []
packages = []
customers = []
reservations = []
itineraries = []
payments = []


class TravelAgency:
    def __init__(self, agency_name):
        self.agency_name = agency_name

    def banner(self):
        print("\n" + "=" * 68)
        print(" " * 23 + self.agency_name)
        print("=" * 68)


agency = TravelAgency("TRIPTIDE - TRAVEL AGENCY SYSTEM")


def save_csv(filename, records, fields):
    try:
        file = open(filename, "w", newline="", encoding="utf-8")
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for record in records:
            writer.writerow(record)
        file.close()
    except Exception as error:
        print("Could not save", filename, ":", error)


def load_csv(filename):
    records = []
    try:
        file = open(filename, "r", newline="", encoding="utf-8")
        reader = csv.DictReader(file)
        for row in reader:
            records.append(row)
        file.close()
    except FileNotFoundError:
        return []
    return records


def save_all():
    save_csv(DESTINATION_FILE, destinations,
             ["destination_id", "name", "city", "state_country", "season", "description"])
    save_csv(PACKAGE_FILE, packages,
             ["package_id", "name", "destination_id", "duration", "price", "max_group_size", "services"])
    save_csv(CUSTOMER_FILE, customers,
             ["customer_id", "name", "contact", "email", "address"])

    data = {
        "reservations": reservations,
        "itineraries": itineraries,
        "payments": payments
    }
    try:
        file = open(BOOKING_FILE, "w", encoding="utf-8")
        json.dump(data, file, indent=4)
        file.close()
    except Exception as error:
        print("Could not save booking data:", error)


def load_all():
    global destinations, packages, customers
    global reservations, itineraries, payments

    destinations = load_csv(DESTINATION_FILE)
    packages = load_csv(PACKAGE_FILE)
    customers = load_csv(CUSTOMER_FILE)

    try:
        file = open(BOOKING_FILE, "r", encoding="utf-8")
        data = json.load(file)
        file.close()
        reservations = data.get("reservations", [])
        itineraries = data.get("itineraries", [])
        payments = data.get("payments", [])
    except FileNotFoundError:
        reservations = []
        itineraries = []
        payments = []
    except json.JSONDecodeError:
        print("Warning: bookings.json is damaged. Starting with empty booking records.")
        reservations = []
        itineraries = []
        payments = []

    # Convert numeric CSV fields back to numbers.
    for package in packages:
        package["duration"] = int(package["duration"])
        package["price"] = float(package["price"])
        package["max_group_size"] = int(package["max_group_size"])

    for reservation in reservations:
        reservation["travellers"] = int(reservation["travellers"])
        reservation["base_amount"] = float(reservation.get("base_amount", 0))
        reservation["discount"] = float(reservation.get("discount", 0))
        reservation["tax"] = float(reservation.get("tax", 0))
        reservation["final_amount"] = float(reservation.get("final_amount", 0))

    for payment in payments:
        payment["amount_paid"] = float(payment["amount_paid"])


def add_sample_data():
    global destinations, packages, customers
    if len(destinations) == 0 and len(packages) == 0 and len(customers) == 0:
        destinations = [
            {"destination_id": "D101", "name": "Coorg", "city": "Madikeri",
             "state_country": "Karnataka, India", "season": "October-February",
             "description": "Coffee estates, waterfalls and green hills."},
            {"destination_id": "D102", "name": "Goa", "city": "Panaji",
             "state_country": "Goa, India", "season": "November-February",
             "description": "Beaches, heritage streets and local food."},
            {"destination_id": "D103", "name": "Jaipur", "city": "Jaipur",
             "state_country": "Rajasthan, India", "season": "October-March",
             "description": "Forts, palaces, markets and culture."}
        ]
        packages = [
            {"package_id": "P101", "name": "Coorg Nature Escape", "destination_id": "D101",
             "duration": 3, "price": 6500.0, "max_group_size": 20,
             "services": "Hotel, Breakfast, Local Transport"},
            {"package_id": "P102", "name": "Goa Coastal Break", "destination_id": "D102",
             "duration": 4, "price": 9000.0, "max_group_size": 18,
             "services": "Hotel, Breakfast, Sightseeing"},
            {"package_id": "P103", "name": "Jaipur Heritage Trail", "destination_id": "D103",
             "duration": 3, "price": 7500.0, "max_group_size": 15,
             "services": "Hotel, Guide, Fort Entry"}
        ]
        customers = [
            {"customer_id": "C101", "name": "Aarav Mehta", "contact": "9876543210",
             "email": "aarav@example.com", "address": "Bengaluru"},
            {"customer_id": "C102", "name": "Diya Rao", "contact": "9876501234",
             "email": "diya@example.com", "address": "Mysuru"},
            {"customer_id": "C103", "name": "Kabir Shah", "contact": "9123456780",
             "email": "kabir@example.com", "address": "Pune"}
        ]
        save_all()
        print("Sample destinations, packages and customers have been loaded.")


def find_record(records, key, value):
    for record in records:
        if record[key].lower() == value.lower():
            return record
    return None


def show_records(records, title):
    print("\n---", title, "---")
    if len(records) == 0:
        print("No records found.")
    else:
        for record in records:
            print(record)


def get_number(message, minimum=0):
    while True:
        try:
            number = float(input(message))
            if number < minimum:
                print("Enter a value greater than or equal to", minimum)
            else:
                return number
        except ValueError:
            print("Please enter a valid number.")


def get_integer(message, minimum=1):
    while True:
        try:
            number = int(input(message))
            if number < minimum:
                print("Enter a whole number greater than or equal to", minimum)
            else:
                return number
        except ValueError:
            print("Please enter a valid whole number.")


def valid_date(date_text):
    parts = date_text.split("-")
    if len(parts) != 3:
        return False
    try:
        year = int(parts[0])
        month = int(parts[1])
        day = int(parts[2])
    except ValueError:
        return False

    if year < 1 or month < 1 or month > 12:
        return False

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        days_in_month[1] = 29

    if day < 1 or day > days_in_month[month - 1]:
        return False
    return len(parts[0]) == 4 and len(parts[1]) == 2 and len(parts[2]) == 2


def date_to_day_number(date_text):
    year, month, day = date_text.split("-")
    year = int(year)
    month = int(month)
    day = int(day)
    total = (year - 1) * 365 + (year - 1) // 4 - (year - 1) // 100 + (year - 1) // 400
    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        month_days[1] = 29
    for index in range(month - 1):
        total += month_days[index]
    return total + day


def day_number_to_date(number):
    year = 1
    while True:
        leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
        year_days = 366 if leap else 365
        if number > year_days:
            number -= year_days
            year += 1
        else:
            break

    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        month_days[1] = 29
    month = 1
    while number > month_days[month - 1]:
        number -= month_days[month - 1]
        month += 1
    return str(year).zfill(4) + "-" + str(month).zfill(2) + "-" + str(number).zfill(2)


def calculate_end_date(start_date, duration):
    start_number = date_to_day_number(start_date)
    return day_number_to_date(start_number + duration - 1)


def destination_name(destination_id):
    destination = find_record(destinations, "destination_id", destination_id)
    if destination is None:
        return "Unknown destination"
    return destination["name"]


def booked_seats(package_id):
    total = 0
    for reservation in reservations:
        if reservation["package_id"] == package_id and reservation["status"] != "CANCELLED":
            total += int(reservation["travellers"])
    return total


def remaining_capacity(package):
    return package["max_group_size"] - booked_seats(package["package_id"])


def display_packages():
    print("\nAVAILABLE TOUR PACKAGES")
    if len(packages) == 0:
        print("No packages available.")
    for package in packages:
        print("\n", package["package_id"], "-", package["name"])
        print("Destination:", destination_name(package["destination_id"]))
        print("Duration:", package["duration"], "days | Price: Rs.", package["price"])
        print("Remaining capacity:", remaining_capacity(package), "/", package["max_group_size"])
        print("Services:", package["services"])


def add_destination():
    destination_id = input("Destination ID: ").strip()
    if find_record(destinations, "destination_id", destination_id):
        print("That ID already exists.")
        return
    record = {
        "destination_id": destination_id,
        "name": input("Destination name: ").strip(),
        "city": input("City: ").strip(),
        "state_country": input("State/Country: ").strip(),
        "season": input("Best travel season: ").strip(),
        "description": input("Description: ").strip()
    }
    destinations.append(record)
    save_all()
    print("Destination added.")


def add_package():
    package_id = input("Package ID: ").strip()
    if find_record(packages, "package_id", package_id):
        print("That ID already exists.")
        return
    destination_id = input("Destination ID: ").strip()
    if find_record(destinations, "destination_id", destination_id) is None:
        print("Destination ID does not exist.")
        return
    record = {
        "package_id": package_id,
        "name": input("Package name: ").strip(),
        "destination_id": destination_id,
        "duration": get_integer("Duration in days: "),
        "price": get_number("Price per traveller (Rs.): "),
        "max_group_size": get_integer("Maximum group size: "),
        "services": input("Included services (comma separated): ").strip()
    }
    packages.append(record)
    save_all()
    print("Package added.")


def add_customer():
    customer_id = input("Customer ID: ").strip()
    if find_record(customers, "customer_id", customer_id):
        print("That ID already exists.")
        return
    record = {
        "customer_id": customer_id,
        "name": input("Customer name: ").strip(),
        "contact": input("Contact number: ").strip(),
        "email": input("Email ID: ").strip(),
        "address": input("Address: ").strip()
    }
    customers.append(record)
    save_all()
    print("Customer registered.")


def search_record_menu(records, key, title):
    value = input("Enter " + title + " ID to search: ").strip()
    record = find_record(records, key, value)
    if record:
        print(record)
    else:
        print("Record not found.")


def update_record_menu(records, key, fields, title):
    record_id = input("Enter " + title + " ID to update: ").strip()
    record = find_record(records, key, record_id)
    if record is None:
        print("Record not found.")
        return
    print("Current record:", record)
    for field in fields:
        new_value = input("New " + field + " (press Enter to keep current): ").strip()
        if new_value != "":
            if field in ["duration", "max_group_size"]:
                try:
                    record[field] = int(new_value)
                except ValueError:
                    print("Invalid whole number. Existing value kept.")
            elif field == "price":
                try:
                    record[field] = float(new_value)
                except ValueError:
                    print("Invalid price. Existing value kept.")
            else:
                record[field] = new_value
    save_all()
    print("Record updated.")


def delete_record_menu(records, key, title):
    record_id = input("Enter " + title + " ID to delete: ").strip()
    record = find_record(records, key, record_id)
    if record is None:
        print("Record not found.")
        return
    if title == "Destination":
        for package in packages:
            if package["destination_id"] == record_id:
                print("Cannot delete: a package uses this destination.")
                return
    if title == "Package":
        for reservation in reservations:
            if reservation["package_id"] == record_id:
                print("Cannot delete: booking history uses this package.")
                return
    if title == "Customer":
        for reservation in reservations:
            if reservation["customer_id"] == record_id:
                print("Cannot delete: booking history uses this customer.")
                return
    records.remove(record)
    save_all()
    print(title, "deleted.")


def management_menu(records, key, title, fields, add_function):
    while True:
        print("\n" + title.upper() + " MANAGEMENT")
        print("1. Add")
        print("2. Display all")
        print("3. Search")
        print("4. Update")
        print("5. Delete")
        print("0. Back")
        choice = input("Choice: ")
        if choice == "1":
            add_function()
        elif choice == "2":
            show_records(records, title + " records")
        elif choice == "3":
            search_record_menu(records, key, title)
        elif choice == "4":
            update_record_menu(records, key, fields, title)
        elif choice == "5":
            delete_record_menu(records, key, title)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def filter_packages():
    print("\nFILTER PACKAGES")
    destination_text = input("Destination name (Enter to skip): ").strip().lower()
    minimum_days = input("Minimum duration (Enter to skip): ").strip()
    maximum_days = input("Maximum duration (Enter to skip): ").strip()
    minimum_price = input("Minimum price (Enter to skip): ").strip()
    maximum_price = input("Maximum price (Enter to skip): ").strip()
    season_text = input("Season keyword (Enter to skip): ").strip().lower()

    selected = packages
    if destination_text:
        selected = list(filter(lambda p: destination_text in destination_name(p["destination_id"]).lower(), selected))
    if minimum_days:
        selected = list(filter(lambda p: p["duration"] >= int(minimum_days), selected))
    if maximum_days:
        selected = list(filter(lambda p: p["duration"] <= int(maximum_days), selected))
    if minimum_price:
        selected = list(filter(lambda p: p["price"] >= float(minimum_price), selected))
    if maximum_price:
        selected = list(filter(lambda p: p["price"] <= float(maximum_price), selected))
    if season_text:
        selected = list(filter(
            lambda p: season_text in find_record(destinations, "destination_id", p["destination_id"])["season"].lower(),
            selected))
    show_records(selected, "Filtered packages")


def discount_rate(travellers):
    if travellers >= 10:
        return 0.15
    if travellers >= 5:
        return 0.10
    if travellers >= 3:
        return 0.05
    return 0.0


def create_itinerary(reservation_id, duration, destination):
    print("\nEnter itinerary activities for", duration, "days.")
    for day in range(1, duration + 1):
        print("Day", day)
        activity = input("Activity: ").strip()
        location = input("Location: ").strip()
        start_time = input("Start time (e.g. 09:00 AM): ").strip()
        activity_duration = input("Duration (e.g. 2 hours): ").strip()
        itineraries.append({
            "reservation_id": reservation_id,
            "day": day,
            "activity": activity,
            "location": location,
            "start_time": start_time,
            "duration": activity_duration
        })


def create_reservation():
    reservation_id = input("Reservation ID: ").strip()
    if find_record(reservations, "reservation_id", reservation_id):
        print("Reservation ID already exists.")
        return
    customer_id = input("Customer ID: ").strip()
    package_id = input("Package ID: ").strip()
    customer = find_record(customers, "customer_id", customer_id)
    package = find_record(packages, "package_id", package_id)
    if customer is None:
        print("Customer ID does not exist.")
        return
    if package is None:
        print("Package ID does not exist.")
        return

    travellers = get_integer("Number of travellers: ")
    if travellers > remaining_capacity(package):
        print("Not enough seats. Remaining capacity:", remaining_capacity(package))
        return

    start_date = input("Travel start date (YYYY-MM-DD): ").strip()
    if not valid_date(start_date):
        print("Invalid date. Use a real date in YYYY-MM-DD format.")
        return
    end_date = calculate_end_date(start_date, package["duration"])

    base_amount = package["price"] * travellers
    discount = base_amount * discount_rate(travellers)
    taxable_amount = base_amount - discount
    tax = taxable_amount * 0.05
    final_amount = taxable_amount + tax

    reservation = {
        "reservation_id": reservation_id,
        "customer_id": customer_id,
        "package_id": package_id,
        "start_date": start_date,
        "end_date": end_date,
        "travellers": travellers,
        "status": "CONFIRMED",
        "base_amount": base_amount,
        "discount": discount,
        "tax": tax,
        "final_amount": final_amount
    }
    reservations.append(reservation)
    print("\nBooking amount summary")
    print("Base amount: Rs.", round(base_amount, 2))
    print("Group discount: Rs.", round(discount, 2))
    print("Tax (5%): Rs.", round(tax, 2))
    print("Final payable: Rs.", round(final_amount, 2))

    create_itinerary(reservation_id, package["duration"], destination_name(package["destination_id"]))

    payment_id = input("Payment ID: ").strip()
    amount_paid = get_number("Amount paid (Rs.): ")
    payment_status = "PAID" if amount_paid >= final_amount else "PARTIAL"
    payments.append({
        "payment_id": payment_id,
        "reservation_id": reservation_id,
        "amount_paid": amount_paid,
        "payment_date": input("Payment date (YYYY-MM-DD): ").strip(),
        "payment_status": payment_status
    })
    save_all()
    print("\nReservation created successfully.")
    confirmation_slip(reservation_id)


def confirmation_slip(reservation_id):
    reservation = find_record(reservations, "reservation_id", reservation_id)
    if reservation is None:
        print("Reservation not found.")
        return
    customer = find_record(customers, "customer_id", reservation["customer_id"])
    package = find_record(packages, "package_id", reservation["package_id"])
    payment = None
    for item in payments:
        if item["reservation_id"] == reservation_id:
            payment = item
    agency.banner()
    print("BOOKING CONFIRMATION SLIP")
    print("-" * 68)
    print("Reservation:", reservation_id, "| Status:", reservation["status"])
    print("Customer:", customer["name"], "| Contact:", customer["contact"])
    print("Package:", package["name"])
    print("Destination:", destination_name(package["destination_id"]))
    print("Travel:", reservation["start_date"], "to", reservation["end_date"])
    print("Travellers:", reservation["travellers"])
    print("Base amount: Rs.", round(reservation["base_amount"], 2))
    print("Discount: Rs.", round(reservation["discount"], 2))
    print("Tax: Rs.", round(reservation["tax"], 2))
    print("Final amount: Rs.", round(reservation["final_amount"], 2))
    print("\nDAY-WISE ITINERARY")
    for item in itineraries:
        if item["reservation_id"] == reservation_id:
            print("Day", item["day"], ":", item["activity"], "|", item["location"],
                  "|", item["start_time"], "|", item["duration"])
    print("\nPAYMENT")
    if payment:
        print("Payment ID:", payment["payment_id"], "| Paid: Rs.", payment["amount_paid"],
              "| Date:", payment["payment_date"], "|", payment["payment_status"])
    else:
        print("No payment record.")
    print("=" * 68)


def cancel_reservation():
    reservation_id = input("Reservation ID to cancel: ").strip()
    reservation = find_record(reservations, "reservation_id", reservation_id)
    if reservation is None:
        print("Reservation not found.")
    elif reservation["status"] == "CANCELLED":
        print("This booking is already cancelled.")
    else:
        reservation["status"] = "CANCELLED"
        for payment in payments:
            if payment["reservation_id"] == reservation_id:
                payment["payment_status"] = "REFUND/REVIEW"
        save_all()
        print("Booking cancelled. Package capacity has been restored.")


def customer_history():
    customer_id = input("Customer ID: ").strip()
    customer = find_record(customers, "customer_id", customer_id)
    if customer is None:
        print("Customer not found.")
        return
    print("\nBooking history for", customer["name"])
    for reservation in reservations:
        if reservation["customer_id"] == customer_id:
            package = find_record(packages, "package_id", reservation["package_id"])
            print(reservation["reservation_id"], "|", package["name"],
                  "|", reservation["start_date"], "|", reservation["status"],
                  "| Rs.", reservation["final_amount"])


def package_report():
    package_id = input("Package ID: ").strip()
    package = find_record(packages, "package_id", package_id)
    if package is None:
        print("Package not found.")
        return
    print("\nReservations for", package["name"])
    for reservation in reservations:
        if reservation["package_id"] == package_id:
            print(reservation["reservation_id"], "| Customer:", reservation["customer_id"],
                  "| Travellers:", reservation["travellers"], "|", reservation["status"])


def confirmed_reservations():
    return list(filter(lambda r: r["status"] != "CANCELLED", reservations))


def analytics_report():
    confirmed = confirmed_reservations()
    cancelled = list(filter(lambda r: r["status"] == "CANCELLED", reservations))
    traveller_counts = list(map(lambda r: r["travellers"], confirmed))
    booking_amounts = list(map(lambda r: r["final_amount"], confirmed))
    total_travellers = reduce(lambda total, count: total + count, traveller_counts, 0)
    total_revenue = reduce(lambda total, amount: total + amount, booking_amounts, 0)
    average_value = total_revenue / len(confirmed) if len(confirmed) > 0 else 0

    print("\n" + "=" * 68)
    print("                 TRIPTIDE ANALYTICS DASHBOARD")
    print("=" * 68)
    print("Total bookings:", len(reservations))
    print("Confirmed bookings:", len(confirmed))
    print("Cancelled bookings:", len(cancelled))
    print("Confirmed travellers:", total_travellers)
    print("Confirmed revenue: Rs.", round(total_revenue, 2))
    print("Average confirmed booking value: Rs.", round(average_value, 2))

    destination_totals = {}
    package_totals = {}
    destination_revenue = {}
    customer_totals = {}
    month_totals = {}
    month_revenue = {}
    duration_demand = {}
    price_demand = {}

    for reservation in confirmed:
        package = find_record(packages, "package_id", reservation["package_id"])
        destination_id = package["destination_id"]
        destination_totals[destination_id] = destination_totals.get(destination_id, 0) + 1
        package_totals[package["package_id"]] = package_totals.get(package["package_id"], 0) + 1
        destination_revenue[destination_id] = destination_revenue.get(destination_id, 0) + reservation["final_amount"]
        customer_totals[reservation["customer_id"]] = customer_totals.get(reservation["customer_id"], 0) + 1
        month = reservation["start_date"][:7]
        month_totals[month] = month_totals.get(month, 0) + 1
        month_revenue[month] = month_revenue.get(month, 0) + reservation["final_amount"]
        duration_demand[package["duration"]] = duration_demand.get(package["duration"], 0) + 1

        if package["price"] < 7000:
            price_range = "Below Rs. 7000"
        elif package["price"] <= 9000:
            price_range = "Rs. 7000-9000"
        else:
            price_range = "Above Rs. 9000"
        price_demand[price_range] = price_demand.get(price_range, 0) + 1

    print("\nTOP DESTINATIONS")
    top_destinations = sorted(destination_totals.items(), key=lambda item: item[1], reverse=True)[:3]
    if len(top_destinations) == 0:
        print("No confirmed booking data.")
    for destination_id, count in top_destinations:
        print(destination_name(destination_id), "-", count, "bookings")

    print("\nTOP TOUR PACKAGES")
    top_packages = sorted(package_totals.items(), key=lambda item: item[1], reverse=True)[:3]
    for package_id, count in top_packages:
        print(find_record(packages, "package_id", package_id)["name"], "-", count, "bookings")

    print("\nDESTINATION REVENUE")
    if len(destination_revenue) > 0:
        best_destination = max(destination_revenue, key=destination_revenue.get)
        print("Highest revenue:", destination_name(best_destination),
              "| Rs.", round(destination_revenue[best_destination], 2))
    else:
        print("No confirmed revenue yet.")

    print("\nBOOKINGS AND REVENUE BY TRAVEL MONTH")
    for month in sorted(month_totals):
        print(month, "| Bookings:", month_totals[month],
              "| Revenue: Rs.", round(month_revenue[month], 2))
    if len(month_totals) > 0:
        peak_month = max(month_totals, key=month_totals.get)
        print("Peak travel month:", peak_month)

    print("\nPACKAGE CAPACITY UTILIZATION")
    for package in packages:
        used = booked_seats(package["package_id"])
        percentage = (used / package["max_group_size"]) * 100
        print(package["name"], ":", round(percentage, 2), "%")

    print("\nCUSTOMERS WITH MOST BOOKINGS")
    top_customers = sorted(customer_totals.items(), key=lambda item: item[1], reverse=True)
    for customer_id, count in top_customers[:3]:
        print(find_record(customers, "customer_id", customer_id)["name"], "-", count, "bookings")

    print("\nDEMAND BY PACKAGE DURATION")
    for duration in sorted(duration_demand):
        print(duration, "days:", duration_demand[duration], "bookings")

    print("\nDEMAND BY PACKAGE PRICE RANGE")
    for price_range in price_demand:
        print(price_range + ":", price_demand[price_range], "bookings")
    print("=" * 68)


def report_menu():
    while True:
        print("\nREPORTS")
        print("1. Customer-wise booking history")
        print("2. Package-wise reservation report")
        print("3. Overall analytics summary")
        print("4. Display all reservations")
        print("5. Display all payments")
        print("0. Back")
        choice = input("Choice: ")
        if choice == "1":
            customer_history()
        elif choice == "2":
            package_report()
        elif choice == "3":
            analytics_report()
        elif choice == "4":
            show_records(reservations, "Reservations")
        elif choice == "5":
            show_records(payments, "Payments")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def main_menu():
    load_all()
    add_sample_data()
    while True:
        agency.banner()
        print("1. Destination management")
        print("2. Tour package management")
        print("3. Customer management")
        print("4. Display available packages")
        print("5. Filter packages")
        print("6. Create reservation and itinerary")
        print("7. Cancel reservation")
        print("8. Print booking confirmation slip")
        print("9. Reports and analytics")
        print("10. Save all data")
        print("0. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            management_menu(destinations, "destination_id", "Destination",
                             ["name", "city", "state_country", "season", "description"], add_destination)
        elif choice == "2":
            management_menu(packages, "package_id", "Package",
                             ["name", "destination_id", "duration", "price", "max_group_size", "services"], add_package)
        elif choice == "3":
            management_menu(customers, "customer_id", "Customer",
                             ["name", "contact", "email", "address"], add_customer)
        elif choice == "4":
            display_packages()
        elif choice == "5":
            try:
                filter_packages()
            except ValueError:
                print("Invalid filter value. Please enter numeric duration and price values.")
        elif choice == "6":
            create_reservation()
        elif choice == "7":
            cancel_reservation()
        elif choice == "8":
            confirmation_slip(input("Reservation ID: ").strip())
        elif choice == "9":
            report_menu()
        elif choice == "10":
            save_all()
            print("All data saved.")
        elif choice == "0":
            save_all()
            print("Thank you for using TripTide. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


main_menu()
