from abc import ABC, abstractmethod
from typing import List

class State(ABC):
   
    @abstractmethod
    def __eq__(self, other: object) -> bool:
       
        pass

    @abstractmethod
    def __hash__(self) -> int:
        
        pass

class Action(ABC):
    
    @abstractmethod
    def __str__(self) -> str:
       
        pass

class ActionsFunction(ABC):
    
    @abstractmethod
    def actions(self, state: State) -> List[Action]:
      
        pass

class ResultFunction(ABC):
  
    @abstractmethod
    def result(self, state: State, action: Action) -> State:
       
        pass

class GoalTestFunction(ABC):
   
    @abstractmethod
    def is_goal_state(self, state: State) -> bool:
      
        pass

class StepCostFunction(ABC):
  
    @abstractmethod
    def cost(self, action: Action) -> int:
       
        pass
