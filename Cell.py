import State as State

class Cell:
    def __init__(self, is_mine = False, state = State.State.hidden):
        self.__is_mine = is_mine
        self.__state = state
        self.__neighbors = 0

    def get_state(self):
        return self.__state
    def get_is_mine(self):
        return self.__is_mine
    #returns how many "bomb-neighbors" this cell has
    def get_neighbors(self):
        return self.__neighbors
    #change the cell state into 'revealed'
    def reveal(self):
        self.__state = State.State.revealed
    def set_neighbors(self, num):
        self.__neighbors = num
    #change the cell state into 'flagged' if it's 'hidden' and vice versa
    def flag(self):
        if self.__state == State.State.hidden:
            self.__state = State.State.flagged
        elif self.__state == State.State.flagged:
            self.__state = State.State.hidden
