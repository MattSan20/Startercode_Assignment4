from movie_booking.booking_system import BookingSystem    # the class that applies the booking rules
from movie_booking.customer import Customer   # the app's customer class
from movie_booking.movie import Movie   # the app's movie class


# turns the app's exact messages into simple business reasons, so tests never depend on the wording
REJECTION_REASONS = {
    "Customer does not meet age requirement": "underage",
    "Invalid ticket quantity": "invalid ticket quantity",
    "Not enough seats available": "not enough seats",
    "Movie sold out": "sold out",
}


class BookingDriver:
    """The Application Driver Layer: the only place the acceptance tests touch the app."""

    def __init__(self):
        self.system = BookingSystem()  # one booking system for the scenario
        self.movie = None # set in the Given step
        self.customer = None  # set in the Given step
        self.result = None  # set in the When step

    # Given (setting up situation)

    def movie_has_seats(self, seats, title="Brand New Day"):
        self.movie = Movie(title, seats)  # makes a movie with that many seats open

    def movie_is_sold_out(self, title="Brand New Day"):
        self.movie_has_seats(0, title) # sold out just means 0 seats left

    def customer_age(self, age, name="Bob"):
        self.customer = Customer(name, age) # makes a customer with that age

    # When (the action)

    def customer_books_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)   # tries the booking and keeps the result

    # Then (checking outcome)

    def booking_was_successful(self):
        return self.result["success"] is True # True if the booking went through

    def booking_was_rejected(self):
        return self.result["success"] is False # True if the booking was refused

    def rejection_reason(self):
        message = self.result["message"]  # the app's actual message
        return REJECTION_REASONS.get(message, message) # the business reason, or the raw message if it's one we don't know

    def seats_remaining(self):
        return self.movie.available_seats# how many seats the movie has left now