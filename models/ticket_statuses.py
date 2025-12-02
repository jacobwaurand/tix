from enum import Enum

class TicketStatus(Enum):
    TO_DO = 0
    IN_PROGRESS = 1
    DONE = 2

    def __str__(self):
        return self.name.replace("_", " ").title()