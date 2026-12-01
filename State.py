import enum as en
#every state gets a number using enumerate
class State(en.Enum):
    hidden = 0
    revealed = 1
    flagged = 2

