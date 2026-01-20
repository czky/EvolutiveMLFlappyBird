import torch
import sys

WIDTH = 1200
HEIGHT = 600
GAME_AREA_WIDTH = 800
FPS = 0   
PIPE_SPEED = 5
PIPE_GAP = 160
PIPE_FREQ = 1500

def load_cpu_profile():
    print("\nLOADING CPU PROFILE (Many Universes, Small Populations)")
    return {
        "DEVICE": torch.device("cpu"),
        "NUM_SIMULATIONS": 20,    
        "TARGET_WINS": 100,
        "WIN_SCORE": 1000,
        "TRIBES": [
            {"name": "Red", "color": (255, 100, 100), "pop_size": 20, "mutation_rate": 0.05, "mutation_power": 0.5, "elitism": 2},
            {"name": "Blue", "color": (100, 100, 255), "pop_size": 20, "mutation_rate": 0.2, "mutation_power": 1.0, "elitism": 2},
            {"name": "Green", "color": (100, 255, 100), "pop_size": 20, "mutation_rate": 0.01, "mutation_power": 0.1, "elitism": 5}
        ]
    }

def load_gpu_profile():
    print("\nLOADING GPU PROFILE (One Massive Universe, Huge Populations)")
    if not torch.cuda.is_available():
        print("WARNING: GPU REQUESTED BUT NOT FOUND. FALLING BACK TO CPU")
        return load_cpu_profile()
        
    return {
        "DEVICE": torch.device("cuda"),
        "NUM_SIMULATIONS": 1,     
        "TARGET_WINS": 200,
        "WIN_SCORE": 1000,
        "TRIBES": [
            {"name": "Red", "color": (255, 100, 100), "pop_size": 1000, "mutation_rate": 0.05, "mutation_power": 0.5, "elitism": 50},
            {"name": "Blue", "color": (100, 100, 255), "pop_size": 1000, "mutation_rate": 0.2, "mutation_power": 1.0, "elitism": 20},
            {"name": "Green", "color": (100, 255, 100), "pop_size": 1000, "mutation_rate": 0.01, "mutation_power": 0.1, "elitism": 100}
        ]
    }


if "--cpu" in sys.argv:
    profile = load_cpu_profile()
elif "--gpu" in sys.argv:
    profile = load_gpu_profile()
else:
    
    print(">>> NO FLAG DETECTED. (Use --cpu or --gpu). Auto-detecting best hardware...")
    if torch.cuda.is_available():
        profile = load_gpu_profile()
    else:
        profile = load_cpu_profile()

DEVICE = profile["DEVICE"]
NUM_SIMULATIONS = profile["NUM_SIMULATIONS"]
TARGET_WINS = profile["TARGET_WINS"]
WIN_SCORE = profile["WIN_SCORE"]
TRIBES = profile["TRIBES"]

INPUT_SIZE = 4
HIDDEN_SIZE = 6
OUTPUT_SIZE = 1

print(f"--- RUNNING ON: {DEVICE} | SIMS: {NUM_SIMULATIONS} | POP/TRIBE: {TRIBES[0]['pop_size']} ---")
