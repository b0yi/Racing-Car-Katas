import pytest
import turn_ticket

def test_turn_ticket_init():
    ticket = turn_ticket.TurnTicket(42)
    assert ticket.turnNumber == 42

def test_next_turn_number_sequence():
    # Reset the static variable to capture initial behavior
    turn_ticket.TurnNumberSequence._turnNumber = -1
    assert turn_ticket.TurnNumberSequence.next_turn_number() == 0
    assert turn_ticket.TurnNumberSequence.next_turn_number() == 1
    assert turn_ticket.TurnNumberSequence.next_turn_number() == 2

def test_ticket_dispenser_get_turn_ticket():
    # Reset the static variable to capture initial behavior
    turn_ticket.TurnNumberSequence._turnNumber = -1
    dispenser = turn_ticket.TicketDispenser()
    ticket1 = dispenser.getTurnTicket()
    assert ticket1.turnNumber == 0
    ticket2 = dispenser.getTurnTicket()
    assert ticket2.turnNumber == 1
    ticket3 = dispenser.getTurnTicket()
    assert ticket3.turnNumber == 2