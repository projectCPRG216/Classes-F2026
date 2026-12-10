#
# appointment - The Appointment class for the Hair Salon system
#
# Author:
# Version/Date:
#


# A class is a blueprint; each object made from it is one time slot
class Appointment:
    """One 1-hour appointment slot in the salon calendar."""

    # The constructor runs when an object is created
    def __init__(self, day_of_week, start_time_hour):
        """Create an available (empty) appointment for a day and hour."""
        # Two underscores make an attribute private (hidden outside the class)
        self.__client_name = ""
        self.__client_phone = ""
        self.__appt_type = 0
        self.__day_of_week = day_of_week
        self.__start_time_hour = start_time_hour

    # ---------- Getters ----------
    # Return the client's name
    def get_client_name(self):
        return self.__client_name

    # Return the client's phone number
    def get_client_phone(self):
        return self.__client_phone

    # Return the type number (0 to 4)
    def get_appt_type(self):
        return self.__appt_type

    # Return the day of this slot
    def get_day_of_week(self):
        return self.__day_of_week

    # Return the starting hour (24 hour clock)
    def get_start_time_hour(self):
        return self.__start_time_hour

    def get_appt_type_desc(self):
        """Return the appointment type as text."""
        # Match the type number to its description
        if self.__appt_type == 1:
            description = "Mens Cut"
        elif self.__appt_type == 2:
            description = "Ladies Cut"
        elif self.__appt_type == 3:
            description = "Mens Colouring"
        elif self.__appt_type == 4:
            description = "Ladies Colouring"
        else:
            description = "Available"
        return description

    def get_end_time_hour(self):
        """All appointments are one hour long."""
        return self.__start_time_hour + 1

    # ---------- Setters ----------
    # Change the client's name
    def set_client_name(self, client_name):
        self.__client_name = client_name

    # Change the client's phone number
    def set_client_phone(self, client_phone):
        self.__client_phone = client_phone

    # Change the type number
    def set_appt_type(self, appt_type):
        self.__appt_type = appt_type

    # ---------- Other methods ----------
    # Booking fills in all three client details at once
    def schedule(self, client_name, client_phone, appt_type):
        """Book this appointment for a client."""
        self.__client_name = client_name
        self.__client_phone = client_phone
        self.__appt_type = appt_type

    # Cancelling empties the details; the day and hour stay
    def cancel(self):
        """Make this appointment available again."""
        # Two underscores make an attribute private (hidden outside the class)
        self.__client_name = ""
        self.__client_phone = ""
        self.__appt_type = 0

    def format_record(self):
        """Return the appointment as one line for the CSV file."""
        # Join the values with commas; {:02d} shows 9 as 09
        return "{},{},{},{},{:02d}".format(self.__client_name,
                                           self.__client_phone,
                                           self.__appt_type,
                                           self.__day_of_week,
                                           self.__start_time_hour)

    def __str__(self):
        """Return the appointment formatted for the screen."""
        # {:20s} pads text to 20 characters so the columns line up
        return "{:20s}{:15s}{:10s}{:02d}:00  -  {:02d}:00     {}".format(
            self.__client_name,
            self.__client_phone,
            self.__day_of_week,
            self.__start_time_hour,
            self.get_end_time_hour(),
            self.get_appt_type_desc())
