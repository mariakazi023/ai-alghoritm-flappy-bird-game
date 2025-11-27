from typing import List, Tuple, Dict
from collections import deque
from interfaces import *


class FlappyBirdState(State):
    def __init__(self, row: int, column: int):
        self.row = row
        self.column = column

    def __eq__(self, other):
        return isinstance(other, FlappyBirdState) and self.row == other.row and self.column == other.column

    def __hash__(self):
        return hash((self.row, self.column))

    def __str__(self):
        return f"State({self.row},{self.column})"

class FlappyBirdAction(Action):
    def __init__(self, dr: int, dc: int):
        self.dr = dr
        self.dc = dc

    def __str__(self):
        return f"Action({self.dr}, {self.dc})"

class FlappyActionsFunction(ActionsFunction):
    def __init__(self, board):
        self.board = board
        self.positions = [FlappyBirdAction(1,1), FlappyBirdAction(-1,1)]
    
    def actions(self, state) -> List[FlappyBirdAction]:
        good_positions = []

        for position in self.positions:
            nr, nc = state.row + position.dr, state.column + position.dc
            if 0 <= nr< self.board.num_rows and 0<=nc<self.board.num_columns and self.board.get_value(nr, nc) != 'X':
                good_positions.append(position)
        return good_positions


class FlappyBirdResultFunction(ResultFunction):
    def result(self, state: FlappyBirdState, action: FlappyBirdAction) -> FlappyBirdState:
        return FlappyBirdState(state.row + action.dr, state.column + action.dc)

class FlappyBirdGoalTestFunction(GoalTestFunction):
    def __init__(self, board):
        self.board = board

    def is_goal_state(self, state: FlappyBirdState) -> bool:
       
        return state.column == self.board.num_columns - 1

class FlappyBirdStepCostFunction(StepCostFunction):
    def cost(self, action: FlappyBirdAction ) -> int:
        return 1 if action.dr == -1 else 0
