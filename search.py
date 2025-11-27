from problem import Problem
from problem_definition import *
from typing import List, Tuple, Dict
from collections import deque
class Search:
    def __init__(self, problem: Problem):
        self.problem = problem
        


    def bfs(self): 
        initial_state = self.problem.initial_state
        goal_test = self.problem.goal_test
        actions_function = self.problem.actions_function
        result_function = self.problem.result_function
        cost_function = self.problem.step_cost_function


        que = deque([(initial_state, 0, [initial_state])])
        number_of_jumps = 0
        visited = {initial_state}
        path = None

        while que: 
           current_state, current_jumps, current_path = que.pop()
           if goal_test.is_goal_state(current_state):
               path = current_path
               number_of_jumps = current_jumps
               print("Solution found!")
               break
           for action in actions_function.actions(current_state):
               next_state = result_function.result(current_state, action)

               if next_state not in visited:
                    next_jumps = current_jumps + cost_function.cost(action)
                    next_path = current_path + [next_state]
                    visited.add(next_state)
                    que.append((next_state, next_jumps, next_path))
        
        return number_of_jumps, path
               
           
             


    def min_jumps_modified_bfs(self):
        """ board = self.problem.board """
        initial_state = self.problem.initial_state
        goal_test = self.problem.goal_test
        actions_function = self.problem.actions_function
        result_function = self.problem.result_function
        cost_function = self.problem.step_cost_function

        que = deque([(initial_state, 0, [initial_state])])
        visited: Dict[FlappyBirdState, float] = {}

        best_path = None
        minimal_jumps = float('inf')

        while que:
            current_state, jumps, path = que.popleft()

            if goal_test.is_goal_state(current_state):
                if jumps < minimal_jumps:
                    minimal_jumps = jumps
                    best_path = path
                continue
           
            for action in actions_function.actions(current_state):
                next_state = result_function.result(current_state, action)
                
                jump_cost = jumps + cost_function.cost(action)

                if next_state not in visited or jump_cost < visited[next_state]:
                    visited[next_state] = jump_cost
                    que.append((next_state, jump_cost, path + [next_state]))

        return minimal_jumps, best_path
