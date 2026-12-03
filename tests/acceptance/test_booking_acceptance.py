import pytest # test framework (fixtures + running the tests)

from drivers.booking_driver import BookingDriver# the tests only ever talk to the driver, never the app classes


@pytest.fixture
def driver():
    return BookingDriver()# every test gets a fresh driver, so tests don't affect each other


#Success
def test_customer_books_tickets(driver):
    """
    Scenario: Successful Booking (Business rules 1-4)
    Given a movie with 20 available seats
    And a customer that is 25 years of age
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats will remain availble
    """
    #given
    driver.movie_has_seats(20)
    driver.customer_age(25)
    #when
    driver.customer_books_tickets(2)
    #then
    assert driver.booking_was_successful()
    assert driver.seats_remaining() == 18

def test_minimuim_age_can_buy_tickets(driver):
    """
    Scenario: Customer at minimum age (Business rule 1-4)
    Given a movie has 10 available seats
    and a customer is 13 years old
    When the customer books 1 ticket
    Then the booking is successful
    and 9 seats remain available
    """
    #given
    driver.movie_has_seats(10)
    driver.customer_age(13)
    #when
    driver.customer_books_tickets(1)
    #then
    assert driver.booking_was_successful()
    assert driver.seats_remaining() == 9


#Fail
def test_invalid_ticket_quantity(driver):
    """
    Scenario: Invalid ticket quantity (Business rule 2)
    Given a movie has 20 seats available
    And a customer is 25 years old
    When the customer buys 0 tickets
    Then the booking system rejects it beacasue it's an invalid quantity
    And 20 seats 
    remain available
    """
    #given
    driver.movie_has_seats(20)
    driver.customer_age(25)
    #when
    driver.customer_books_tickets(0)
    #then
    assert driver.booking_was_rejected()
    assert driver.rejection_reason() == "invalid ticket quantity"
    assert driver.seats_remaining() == 20

def test_insufficient_seat_amount(driver):
    """
    Scenario: Insufficient seats (Business rule 3)
    Given a movie has 2 seats available
    And a customer is 25 years old
    When the customer books 4 tickets
    Then the booking fails becasue there isn't enough available seats
    and 2 seats remain
    """
    #given
    driver.movie_has_seats(2)
    driver.customer_age(25)
    #when
    driver.customer_books_tickets(4)
    #then
    assert driver.booking_was_rejected()
    assert driver.rejection_reason() == "not enough seats"
    assert driver.seats_remaining() == 2

def test_movie_sold_out(driver):
    """
    Scenario: Sold out movie (Business rule 5)
    Given a movie is sold out
    And a customer is 25 years old
    When a customer buys 1 ticket
    Then the booking is denied because there are no more tickets
    And 0 seats are left
    """
    #given
    driver.movie_has_seats(0)
    driver.customer_age(25)
    #when
    driver.customer_books_tickets(1)
    #then
    assert driver.booking_was_rejected()
    assert driver.rejection_reason() == "sold out"
    assert driver.seats_remaining() == 0

def test_customer_is_underage(driver):
    """
    Scenario: Underage customer
    Given a movie has 20 seats available
    And a customer is 10 years old
    When the customer books 1 ticket
    Then the booking is rejected because the customer is too young
    And 20 seats are left
    """
    #given
    driver.movie_has_seats(20)
    driver.customer_age(10)
    #when
    driver.customer_books_tickets(1)
    #then
    assert driver.booking_was_rejected()
    assert driver.rejection_reason() == "underage"
    assert driver.seats_remaining() == 20
    

