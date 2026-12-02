import argparse  # built-in module that reads arguments typed after the command

from movie_booking import __version__  # the package version, so --version can print it
from movie_booking.booking_system import BookingSystem  # the class that applies the booking rules
from movie_booking.customer import Customer# a customer with a name and age
from movie_booking.movie import Movie # a movie with a title and number of seats

def build_parser():
    parser = argparse.ArgumentParser(prog="movie-booking", description = "Book tickets for a movie. ") #prog means the name shown in the help text
    parser.add_argument("--movie", default="Brand New Day", help="movie title") #each option has a default option, so the command can work with no arguements
    parser.add_argument("--seats", type=int, default=20, help="seats availble for that movie") #turns typed text into number
    parser.add_argument("--name", default="Bob", help="customer name")
    parser.add_argument("--age", type=int, default=20, help="customer age")
    parser.add_argument("--tickets", type=int, default=2, help="number of tickets to book")
    parser.add_argument("--version", action="version", version="%(prog)s" + __version__) #Prints name and version, then stops
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv) #read what was typed in the terminal, tests pass their own list
    movie = Movie(args.movie, args.seats) #Make move from the options
    customer = Customer(args.name, args.age) #make customer from options
    result = BookingSystem().book_ticket(customer, movie, args.tickets) #try to book movie, returns a dictionary with success amd message

    print(f"Movie: {movie.title}")
    print(f"Customer: {customer.name}(age {customer.age})")
    print(f"Tickets Requested: {args.tickets}") 
    print(f"Result: {result['message']}") #message from the booking system
    print(f"Seats remaining: {movie.available_seats}") #only goes down if booking worked
    return 0 if result["success"] else 1 #exit code 0 means it worked, 1 means it didnt


if __name__ == "__main__":
    raise SystemExit(main()) #lets you run it with python-m
