#
# appt_manager - Appointment Management System for the Hair Salon
#
# Author:
# Version/Date:
#
# os lets us check whether a file exists
import os
# Use our Appointment class, with the short name ap
import appointment as ap


def create_weekly_calendar(appt_list):
    """Fill the list with available slots, Monday to Saturday, 9 to 16."""
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
            "Saturday"]
    # Start with an empty list
    appt_list.clear()
    # Outer loop goes through days; inner loop through hours 9 to 16
    for day in days:
        for hour in range(9, 17):
            appt_list.append(ap.Appointment(day, hour))


def load_scheduled_appointments(appt_list):
    """Load booked appointments from a file. Return how many were loaded."""
    # Ask the user for the name of the file
    filename = input("Enter appointment filename: ")
    # Keep asking until the file exists
    while not os.path.isfile(filename):
        filename = input("File not found. Re-enter appointment filename: ")

    # Count the appointments as we go
    count = 0
    file = open(filename, "r")
    # Read the file one line at a time
    for line in file:
        # Skip blank lines
        if line.strip() != "":
            # Remove the newline, then cut the line apart at each comma
            values = line.strip().split(",")
            name = values[0]
            phone = values[1]
            appt_type = int(values[2])
            day = values[3]
            hour = int(values[4])

            # Find the matching slot in the calendar
            appt = find_appointment_by_time(appt_list, day, hour)
            # Book it only if that slot was found
            if appt is not None:
                appt.schedule(name, phone, appt_type)
                count += 1
    # Close the file when finished
    file.close()
    return count


def print_menu():
    """Show the menu until the user enters a valid choice, then return it."""
    # The only menu entries we accept
    valid_choices = ["1", "2", "3", "4", "5", "6", "7", "9"]
    choice = ""
    # Repeat the menu until the choice is valid
    while choice not in valid_choices:
        print()
        print("=" * 38)
        print("    Hair Salon Appointment Manager")
        print("=" * 38)
        print(" 1) Schedule an appointment")
        print(" 2) Find appointment by name")
        print(" 3) Print calendar for a specific day")
        print(" 4) Cancel an appointment")
        print(" 5) Change an appointment")
        print(" 6) Calculate total fees for a day")
        print(" 7) Calculate total weekly fees")
        print(" 9) Exit the system")
        choice = input("Enter your selection: ")
        if choice not in valid_choices:
            print("\nInvalid option")
    # Turn the text into a number
    return int(choice)


def input_day(prompt):
    """Ask for a day and return it capitalized, e.g. 'monday' -> 'Monday'."""
    # strip removes extra spaces; title capitalizes the first letter
    return input(prompt).strip().title()


def input_hour():
    """Ask for a start hour. Return -1 if it is not a whole number."""
    text = input("Enter start hour (24 hour clock): ").strip()
    # Only convert to a number if the text is all digits
    if text.isdigit():
        hour = int(text)
    else:
        hour = -1
    return hour


def find_appointment_by_time(appt_list, day, start_hour):
    """Return the appointment at this day and hour, or None."""
    # Check the appointments one at a time
    for appt in appt_list:
        if (appt.get_day_of_week() == day
                and appt.get_start_time_hour() == start_hour):
            return appt
    # No slot matched
    return None


def print_table_header():
    """Print the column titles used by both 'show' functions."""
    # Print the column titles, then a line of dashes
    print("\n{:20s}{:15s}{:10s}{:10s}{:10s}{:20s}".format(
        "Client Name", "Phone", "Day", "Start", "End", "Type"))
    print("-" * 85)


def show_appointments_by_name(appt_list, name):
    """Show appointments whose client name contains the text entered."""
    print("Appointments for {}".format(name))
    print_table_header()

    # Remembers whether anything matched
    found = False
    # Check the appointments one at a time
    for appt in appt_list:
        # An available slot has no name, so skip it
        if (appt.get_appt_type() != 0
                and name.lower() in appt.get_client_name().lower()):
            print(appt)
            found = True

    # Tell the user if nothing matched
    if not found:
        print("No appointments found.")


def show_appointments_by_day(appt_list, day):
    """Show every appointment slot for one day."""
    print("Appointments for {}".format(day))
    print_table_header()

    # Check the appointments one at a time
    for appt in appt_list:
        if appt.get_day_of_week() == day:
            print(appt)


def schedule_appointment(appt_list):
    """Menu option 1: book an available time slot."""
    print("\n** Schedule an appointment **")
    # Ask which slot the user wants
    day = input_day("What day: ")
    hour = input_hour()
    # Find the matching slot in the calendar
    appt = find_appointment_by_time(appt_list, day, hour)

    # Check for problems first: no such slot, or wrong status
    if appt is None:
        print("Sorry that time slot is not in the weekly calendar!")
    elif appt.get_appt_type() != 0:
        print("Sorry that time slot is booked already!")
    else:
        name = input("Client Name: ")
        phone = input("Client Phone: ")
        print("Appointment types")
        print("1: Mens Cut $40, 2: Ladies Cut $60, "
              "3: Mens Colouring $40, 4: Ladies Colouring $80")
        appt_type = input("Type of Appointment: ")
        # Keep asking until the type is 1 to 4
        while appt_type not in ["1", "2", "3", "4"]:
            appt_type = input("Invalid type. Type of Appointment: ")
        # Save the booking in the slot
        appt.schedule(name, phone, int(appt_type))
        print("OK, {}'s appointment is scheduled!".format(name))


def cancel_appointment(appt_list):
    """Menu option 4: cancel a booked appointment."""
    print("\n** Cancel an appointment **")
    # Ask which slot the user wants
    day = input_day("What day: ")
    hour = input_hour()
    # Find the matching slot in the calendar
    appt = find_appointment_by_time(appt_list, day, hour)

    # Check for problems first: no such slot, or wrong status
    if appt is None:
        print("Sorry that time slot is not in the weekly calendar!")
    elif appt.get_appt_type() == 0:
        print("That time slot isn't booked and doesn't need to be cancelled")
    else:
        print("Appointment: {} {:02d}:00 - {:02d}:00 for {} "
              "has been cancelled!".format(day, hour,
                                           appt.get_end_time_hour(),
                                           appt.get_client_name()))
        # Clear the slot after printing, so we still have the name
        appt.cancel()


def change_appointment_by_day_time(appt_list):
    """Menu option 5: move a booked appointment to an available slot."""
    print("\nChange an appointment for:")
    # Ask which slot the user wants
    day = input_day("What day: ")
    hour = input_hour()
    # Find the appointment to move
    old_appt = find_appointment_by_time(appt_list, day, hour)

    # It must exist and be booked
    if old_appt is None:
        print("Sorry that time slot is not in the weekly calendar!")
    elif old_appt.get_appt_type() == 0:
        print("That time slot isn't booked and doesn't need to be changed")
    else:
        new_day = input_day("Enter a new day: ")
        new_hour = input_hour()
        # Find the slot to move it to
        new_appt = find_appointment_by_time(appt_list, new_day, new_hour)

        if new_appt is None:
            print("Sorry that time slot is not in the weekly calendar!")
        elif new_appt.get_appt_type() != 0:
            print("The new time slot is already booked")
        else:
            # Copy the details to the new slot, then empty the old one
            name = old_appt.get_client_name()
            new_appt.schedule(name,
                              old_appt.get_client_phone(),
                              old_appt.get_appt_type())
            old_appt.cancel()
            print("Appointment for {} has been changed to:".format(name))
            print("Day = {}".format(new_day))
            print("Time = {}".format(new_hour))


def get_fee(appt_type):
    """Return the price for an appointment type."""
    # Types 1 and 3 cost the same
    if appt_type == 1 or appt_type == 3:
        fee = 40
    elif appt_type == 2:
        fee = 60
    elif appt_type == 4:
        fee = 80
    else:
        fee = 0
    return fee


def calculate_fees_per_day(appt_list):
    """Menu option 6: total the fees for one day."""
    print("\nFees calculation per day....")
    # Ask which day to total
    day = input_day("What day: ")

    # The day is valid if at least one slot has that name
    valid_day = False
    total = 0
    # Check the appointments one at a time
    for appt in appt_list:
        if appt.get_day_of_week() == day:
            valid_day = True
            # Add this slot's fee (available slots add 0)
            total += get_fee(appt.get_appt_type())

    if valid_day:
        print("Total fees for {} is ${}".format(day, total))
    else:
        print("{} is invalid day or the salon is closed".format(day))


def calculate_weekly_fees(appt_list):
    """Menu option 7: total the fees for the whole week."""
    total = 0
    # Check the appointments one at a time
    for appt in appt_list:
        # Add this slot's fee (available slots add 0)
        total += get_fee(appt.get_appt_type())
    print("Total weekly fees is ${}".format(total))


def save_scheduled_appointments(appt_list):
    """Save booked appointments to a file. Return how many were saved."""
    # Ask the user for the name of the file
    filename = input("Enter appointment filename: ")
    # If the file exists, overwrite it or pick another name
    overwrite = "N"
    while os.path.isfile(filename) and overwrite != "Y":
        overwrite = input("File already exists. Do you want to overwrite it "
                          "(Y/N)? ").upper()
        if overwrite != "Y":
            filename = input("Enter appointment filename: ")

    # Count the appointments as we go
    count = 0
    # "w" means write; it replaces any old contents
    file = open(filename, "w")
    # Check the appointments one at a time
    for appt in appt_list:
        # Save only booked slots
        if appt.get_appt_type() != 0:
            file.write(appt.format_record() + "\n")
            count += 1
    # Close the file when finished
    file.close()
    return count


def main():
    """Run the Appointment Management System."""
    # One list holds every slot for the week
    appt_list = []
    print("Starting the Appointment Manager System")
    create_weekly_calendar(appt_list)
    print("Weekly calendar created")

    # Loading old appointments is optional
    answer = input("Would you like to load previously scheduled appointments "
                   "from a file (Y/N)? ")
    if answer.upper() == "Y":
        count = load_scheduled_appointments(appt_list)
        print("{} previously scheduled appointments have been "
              "loaded".format(count))

    # Get a menu choice
    choice = print_menu()
    # Run the chosen option until the user picks 9
    while choice != 9:
        if choice == 1:
            schedule_appointment(appt_list)
        elif choice == 2:
            print("\n** Find appointment by name **")
            name = input("Enter Client Name: ")
            show_appointments_by_name(appt_list, name)
        elif choice == 3:
            print("\n** Print calendar for a specific day **")
            day = input_day("Enter day of week: ")
            show_appointments_by_day(appt_list, day)
        elif choice == 4:
            cancel_appointment(appt_list)
        elif choice == 5:
            change_appointment_by_day_time(appt_list)
        elif choice == 6:
            calculate_fees_per_day(appt_list)
        elif choice == 7:
            calculate_weekly_fees(appt_list)
        # Get a menu choice
        choice = print_menu()

    # Offer to save before the program ends
    print("\n** Exit the system **")
    answer = input("Would you like to save all scheduled appointments "
                   "to a file (Y/N)? ")
    if answer.upper() == "Y":
        count = save_scheduled_appointments(appt_list)
        print("{} scheduled appointments have been successfully "
              "saved".format(count))
    print("Good Bye!")


# Run main only when this file is run directly
if __name__ == "__main__":
    main()
