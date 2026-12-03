Feature: Movie Ticket Booking
As a Customer
I want to book tickets for a movie
So that i can have a seat for the showing

# Successful scenarios

Scenario: Successful Booking
Given a movie with 20 available seats
And a customer that is 25 years of age
When the customer books 2 tickets
Then the booking is successful
And 18 seats will remain availble

Scenario: Customer at minimum age
Given a movie has 10 available seats
and a customer is 13 years old
When the customer books 1 ticket
Then the booking is successful
and 9 seats remain available

# Failed Scenarios

Scenario: Invalid ticket quantity
Given a movie has 20 seats available
And a customer is 25 years old
When the customer buys 0 tickets
Then the booking system rejects it beacasue it's an invalid quantity
And 20 seats remain available

Scenario: Insufficient seats
Given a movie has 2 seats available
And a customer is 25 years old
When the customer books 4 tickets
Then the booking fails becasue there isn't enough available seats
and 2 seats remain

Scenario: Sold out movie
Given a movie is sold out
And a customer is 25 years old
When a customer buys 1 ticket
Then the booking is denied because there are no more tickets
And 0 seats are left

Scenario: Underage customer
Given a movie has 20 seats available
And a customer is 10 years old
When the customer books 1 ticket
Then the booking is rejected because the customer is too young
And 20 seats are left
