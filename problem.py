from interfaces import State, ActionsFunction, ResultFunction, GoalTestFunction, StepCostFunction
from problem_definition import *
class Problem: 
    def __init__(self, board):
        self.board = board
        self.initial_state = FlappyBirdState(0, 0)
        self.actions_function = FlappyActionsFunction(board)
        self.result_function = FlappyBirdResultFunction()
        self.goal_test = FlappyBirdGoalTestFunction(board)
        self.step_cost_function = FlappyBirdStepCostFunction()


