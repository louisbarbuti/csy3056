import pytest
from datetime import datetime, timedelta
from src.component import BookingSystem

# Unit tests for BookingSystem functionality

# Successful booking

def future_date():
    # returns a date in the future for testing purposes
    return (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")

def test_successful_booking():
    system = BookingSystem()
    date = future_date()
    booking = system.book_appointment("John Doe", date, "14:00")
    assert booking['customer'] == "John Doe"
    assert booking['date'] == date
    assert booking['time'] == "14:00"
    assert len(system.bookings) == 1


#  invalid customer names rejected

def test_invalid_customer_name():
    system = BookingSystem()
    date = future_date()
    with pytest.raises(ValueError, match="Value cannot be empty"):
        system.book_appointment("", date, "14:00")

# system rejects appointments made on past dates

def test_past_date_rejection():
    system = BookingSystem()
    with pytest.raises(ValueError, match="Cannot book an appointment in the past"):
        system.book_appointment("John Doe", "2020-01-01", "14:00")

# invalid date rejection

def test_invalid_date_rejection():
    system = BookingSystem()
    with pytest.raises(ValueError, match="Invalid date or time format"):
        system.book_appointment("John Doe", "01-2020-01", "14:00")

# incorrectly formatted times rejected

def test_incorrectly_formatted_times():
    system = BookingSystem()
    date = future_date()
    with pytest.raises(ValueError, match="Invalid date or time format"):
        system.book_appointment("John Doe", date, "25:90")

# duplicate bookings prevented

def test_duplicate_bookings_prevented():
    system = BookingSystem()
    date = future_date()
    system.book_appointment("Sarah Doe", date, "14:00")
    with pytest.raises(ValueError, match="This time slot is already booked"):
        system.book_appointment("John Doe", date, "14:00")

# rejected bookings stay out of booking list

def test_rejected_bookings_excluded():
    system = BookingSystem()
    date = future_date()
    with pytest.raises(ValueError, match="Value cannot be empty"):
        system.book_appointment("", date, "14:00")

    assert len(system.bookings) == 0