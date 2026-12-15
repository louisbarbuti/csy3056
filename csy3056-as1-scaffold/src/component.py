from datetime import datetime
import logging

# logging configured to display info and warnings
logging.basicConfig(level=logging.INFO)



class BookingSystem:

    def __init__(self):
        self.bookings = []

    def book_appointment(self, customer, date, time): #create class to be used when booking appointments
        # validates customer date and time inputs 
        customer = process_value(customer)
        date = process_value(date)
        time = process_value(time)
        
        try:
            appointment_datetime = datetime.strptime(
                date + " " + time,
                "%Y-%m-%d %H:%M"
            ) #formats the date and time into a whole object, and checks date and time follow required format
        except ValueError:
            logging.warning("Invalid date or time format")
            raise ValueError("Invalid date or time format")

        # checks appointment is booked at a valid time 
        if appointment_datetime < datetime.now():
            logging.warning("Attempted to book an appointment in the past")
            raise ValueError("Cannot book an appointment in the past")

        # prevents double booking of same time slot 
        for booking in self.bookings:
            if booking['datetime'] == appointment_datetime:
                logging.warning("Attempted to book an already booked time slot")
                raise ValueError("This time slot is already booked")
        # creates new booking record 
        booking = {
            'customer': customer,
            "date": date,
            "time": time,
            'datetime': appointment_datetime
        }
        # saves booking and records its success with logging
        self.bookings.append(booking)
        logging.info("Appointment booked for {} on {} at {}".format(customer, date, time))
        return booking

def process_value(value):
    # makes sure input is a string and not empty 
    if not isinstance(value, str):
        raise ValueError("Value must be text")

    # rejects empty or inputs that are only spaces
    if not value.strip():
        raise ValueError("Value cannot be empty")
    # removes unecessary spaces from back and front 
    return value.strip()