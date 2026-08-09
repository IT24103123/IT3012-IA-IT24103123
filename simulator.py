# simulator.py
from visual_grid_game import VisualGridHuntGame
from agent import ModelBasedAgent

def run_grid_hunt():
    # Load the updated environment and our new memory-based agent
    env = VisualGridHuntGame()
    agent = ModelBasedAgent()

    print("=== IT3012 Console Simulation Started ===")
    
    while not env.is_done():
        # Fixed: get_percept() no longer takes the 'agent' argument
        percept = env.get_percept()
        
        # Agent decides what to do based on the partial percept
        action = agent.sense_and_act(percept)
        
        # Fixed: execute_action() only takes the action string now
        env.execute_action(action)
        
        # Safely print the current status using .get() to avoid KeyErrors
        # since 'agent_pos' and 'remaining_food' were removed in Practical 02
        print(f"Action: {action} | Food Here: {percept.get('food_here')} | Score: {percept.get('score')}")

    print(f"\nGame Over! Final Score: {env.score} after {env.steps} steps.")

if __name__ == "__main__":
    run_grid_hunt()