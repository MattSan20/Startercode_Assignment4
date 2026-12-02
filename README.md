# Movie Ticket Booking System

A small scale movie ticket booking app for Software Quality 3 Assignment 4

## Business rules

1. Customers must be 13 ytears of age or older to book tickets
2. Ticket qunaity must be greater than 0
3. Customers can't book more tickets thatn there are seats available
4. Successful bookings reduce the amount of available seats
5. Solf out movies won't accept additional bookings

## Install

```
python -m pip install movie_booking_system-1.0.0-py3-none-any.whl
```

## Run

```
movie-booking
movie-booking --movie "Dune" --seats 5 --name Matthew --age 20 --tickets 4
movie-booking --version
```

## Run the tests

```
python -m pip install -r requirements.txt
python -m pytest -v
```
