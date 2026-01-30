class TurnTicket:
    """
    Represents a turn ticket with a unique turn number.
    """
    def __init__(self, turn_number):
        """
        Initializes a TurnTicket with the given turn number.

        Args:
            turn_number (int): The unique turn number for this ticket.
        """
        self.turn_number = turn_number


class TurnNumberSequence:
    """
    Manages a sequence of turn numbers, providing the next turn number incrementally.
    """
    _turn_number = -1

    @staticmethod
    def next_turn_number():
        """
        Increments and returns the next turn number in the sequence.

        Returns:
            int: The next turn number.
        """
        TurnNumberSequence._turn_number += 1
        return TurnNumberSequence._turn_number


class TicketDispenser:
    """
    Dispenses turn tickets by generating the next turn number and creating a ticket.
    """
    def get_turn_ticket(self):
        """
        Generates and returns a new turn ticket with the next turn number.

        Returns:
            TurnTicket: A new turn ticket instance.
        """
        new_turn_number = TurnNumberSequence.next_turn_number()
        new_turn_ticket = TurnTicket(new_turn_number)
        return new_turn_ticket
