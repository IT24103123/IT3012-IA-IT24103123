import random
from collections import deque
import heapq
import math

class GreedyGridAgent:
    """A simple agent that tries to move around systematically to clear the grid."""

    def __init__(self):
        self.actions_pool = ['Up', 'Down', 'Left', 'Right']

    def sense_and_act(self, percept: dict) -> str:
        return random.choice(self.actions_pool)


class SimpleReflexAgent:
    """A purely reactive agent using Condition-Action rules without memory."""
    
    def sense_and_act(self, percept: dict) -> str:
        if percept.get('food_here'):
            return 'Stay' 
            
        if percept.get('wall_ahead'):
            return 'Left' 
            
        return 'Up'


class ModelBasedAgent:
    """An agent that maintains internal state to handle partial observability and escape loops."""
    
    def __init__(self):
        self.last_percept_wall = False
        self.escape_actions = ['Left', 'Right', 'Down', 'Up']
        self.stuck_attempts = 0

    def sense_and_act(self, percept: dict) -> str:
        if percept.get('food_here'):
            return 'Stay'
            
        if percept.get('wall_ahead'):
            if self.last_percept_wall:
                self.stuck_attempts += 1
            else:
                self.stuck_attempts = 0
                
            self.last_percept_wall = True
            return self.escape_actions[self.stuck_attempts % len(self.escape_actions)]
            
        self.last_percept_wall = False
        return 'Up'


class SearchAgent:
    """Problem-Solving Agent for Practical 3 & 4 that uses BFS, DFS, UCS, and A*."""
    
    def __init__(self):
        self.plan = []
        self.active_algo = 'AStar' # Step 1.3: Set A* as the active algorithm

    def sense_and_act(self, percept: dict) -> str:
        if percept.get('food_here'):
            return 'suck'
            
        if not self.plan:
            start_pos = percept['agent_pos']
            walls = percept['walls']
            grid_size = percept['grid_size']
            all_food = percept['all_food']
            
            if not all_food:
                return 'Stay'
                
            best_path = None
            
            for goal_pos in all_food:
                algo = getattr(self, 'active_algo', 'BFS')
                if algo == 'DFS' and hasattr(self, 'dfs_search'):
                    path = self.dfs_search(start_pos, goal_pos, walls, grid_size)
                elif algo == 'UCS' and hasattr(self, 'ucs_search'):
                    path = self.ucs_search(start_pos, goal_pos, walls, grid_size)
                elif algo == 'AStar':
                    path = self.astar_search(start_pos, goal_pos, walls, grid_size)
                else:
                    path = self.bfs_search(start_pos, goal_pos, walls, grid_size)
                    
                if path:
                    if best_path is None or len(path) < len(best_path):
                        best_path = path
                        
            if best_path:
                self.plan = best_path.copy()
            else:
                return 'Stay'
                
        return self.plan.pop(0)

    # Step 1.1: Heuristic Functions
    def manhattan_distance(self, pos, goal):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    def euclidean_distance(self, pos, goal):
        return math.sqrt((pos[0] - goal[0])**2 + (pos[1] - goal[1])**2)

    # Step 1.2: A* Search Algorithm
    def astar_search(self, start_pos, goal_pos, walls, grid_size, heuristic_type='manhattan'):
        width, height = grid_size
        walls_set = set(walls)
        
        frontier = []
        start_h = self.manhattan_distance(start_pos, goal_pos) if heuristic_type == 'manhattan' else self.euclidean_distance(start_pos, goal_pos)
        
        # Format: (f_cost, g_cost, current_pos, path_taken)
        heapq.heappush(frontier, (start_h, 0, start_pos, [])) 
        reached = set()
        
        while frontier:
            f_cost, g_cost, (curr_x, curr_y), path = heapq.heappop(frontier)
            
            if (curr_x, curr_y) == goal_pos:
                return path
                
            if (curr_x, curr_y) in reached:
                continue
            reached.add((curr_x, curr_y))
            
            moves = [
                ('Up', (curr_x, curr_y + 1)),
                ('Down', (curr_x, curr_y - 1)),
                ('Left', (curr_x - 1, curr_y)),
                ('Right', (curr_x + 1, curr_y))
            ]
            
            for action, (next_x, next_y) in moves:
                if 0 <= next_x < width and 0 <= next_y < height:
                    if (next_x, next_y) not in walls_set and (next_x, next_y) not in reached:
                        new_g = g_cost + 1
                        new_h = self.manhattan_distance((next_x, next_y), goal_pos) if heuristic_type == 'manhattan' else self.euclidean_distance((next_x, next_y), goal_pos)
                        new_f = new_g + new_h
                        heapq.heappush(frontier, (new_f, new_g, (next_x, next_y), path + [action]))
                        
        return []

    def bfs_search(self, start_pos, goal_pos, walls, grid_size):
        width, height = grid_size
        walls_set = set(walls)
        queue = deque([(start_pos, [])])
        visited = set([start_pos])
        
        while queue:
            (curr_x, curr_y), path = queue.popleft()
            if (curr_x, curr_y) == goal_pos:
                return path
            
            moves = [
                ('Up', (curr_x, curr_y + 1)),
                ('Down', (curr_x, curr_y - 1)),
                ('Left', (curr_x - 1, curr_y)),
                ('Right', (curr_x + 1, curr_y))
            ]
            
            for action, (next_x, next_y) in moves:
                if 0 <= next_x < width and 0 <= next_y < height:
                    if (next_x, next_y) not in walls_set and (next_x, next_y) not in visited:
                        visited.add((next_x, next_y))
                        queue.append(((next_x, next_y), path + [action]))
        return []