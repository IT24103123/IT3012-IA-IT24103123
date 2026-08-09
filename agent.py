import random

class GreedyGridAgent:
    """A simple agent that tries to move around systematically to clear the grid."""

    def __init__(self):
        self.actions_pool = ['Up', 'Down', 'Left', 'Right']

    def sense_and_act(self, percept: dict) -> str:
        # If standing directly on food, or just wander / move towards coordinates
        pos = percept.get('agent_pos', [0, 0])
        # Simple heuristic or fallback random sweep
        return random.choice(self.actions_pool)


class SimpleReflexAgent:
    """Agent for Practical 2: Reacts purely to immediate percepts without memory."""
    
    def sense_and_act(self, percept: dict) -> str:
        # Strict IF-THEN Condition-Action rules
        if percept.get('food_here'):
            return 'Stay' # Consumes food without moving
            
        if not percept.get('wall_Up'):
            return 'Up'
        elif not percept.get('wall_Right'):
            return 'Right'
        elif not percept.get('wall_Down'):
            return 'Down'
        else:
            return 'Left'


class ModelBasedAgent:
    """Agent for Practical 2: Maintains internal state to escape loops."""
    
    def __init__(self):
        # Initialize internal memory state
        self.last_percept = None
        self.last_action = None
        
    def sense_and_act(self, percept: dict) -> str:
        # Default fallback action
        action = 'Up'
        
        # IF-THEN rules querying the memory state
        if percept.get('food_here'):
            action = 'Stay'
        elif percept.get('wall_ahead') or percept.get('wall_Up'):
            # Query memory: if we are stuck seeing the same wall and just tried Left, try Right instead
            if self.last_percept == percept and self.last_action == 'Left':
                action = 'Right'
            else:
                action = 'Left'
                
        # Record the current percept and action for the next turn (Transition & Sensor Model updates)
        self.last_percept = percept
        self.last_action = action
        
        return action


class SearchAgent:
    """Agent for Practical 3: Offline planning using BFS."""
    
    def bfs_search(self, start_pos, goal_pos, walls, grid_size):
        # Placeholder to return an empty list or None
        return []