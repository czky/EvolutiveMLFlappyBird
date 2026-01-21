# Evolutive ML Flappy Bird

This is a project created in order to implement as much information as possible from two courses that I've picked in my Master's degree -- Machine Learning and Evolutive Systems.

![UI View](assets/ui.png)

## Features:
* Agents / birds use neural networks implemented with PyTorch as brains, evolving over generations via a genetic algorithm implementation
* Tribes / stows are used for competing simultaneously with unique evolutionary hyperparameters:
    * Red tribe: Standard balanced
    * Blue tribe: High mutation rate (so-called explorers)
    * Green tribe: Conservative strategy (low mutation, but high elitism)
* Hardware acceleration where the program automatically detects ROCm / CUDA capable GPUs and chooses between CPU and GPU mode based on that. This was implemented because I wanted to run multi-universe simulations in one run, so the experiments can be more conclusive.
* Interactive visualizer that includes the clone of Flappy Bird created from scratch using PyGame and where users have the possibility of pressing "SPACE" in order to enter "TURBO MODE" -- where the simulation runs faster. The UI also includes live stats and the capability of switching between what universe the user is viewing using the ARROW KEYS.
* Data logging already implemented in the program for a faster verification of the training statistics (Generation, MAX Score, Wins) in a CSV format.

## Installation and prerequisites:
### Prerequisites
* Make sure that Python is installed with a version equal or higher than 3.8, since the program needs the following requirements:
```bash
pip install torch numpy pygame matplotlib
```

* _Note: For GPU acceleration, ensure you have the correct version of PyTorch installed for your hardware (CUDA for NVIDIA, ROCm for AMD)._

## Cloning
* Cloning should be the usual command:
```bash
git clone https://github.com/your-username/evolutive-ml-flappy-bird.git
cd evolutive-ml-flappy-bird
```

### Usage
* For auto-detecting the hardware (recommended command):
```bash
python main.py
```
* For forcing GPU:
```bash
python main.py --cpu
```
* For forcing CPU:
```bash
python main.py --gpu
```

## Project structure explained:
* ```main.py``` handles the game loop, universes and the main event loop
* ```config.py``` is self-explanatory, defines screen dimensions, physics, evolutionary hyperparameters such as population size, mutation rates for CPU and GPU profiles
* ```evolution.py``` contains the selection, crossover and mutation logic for the genetic algorithm
* ```neural_network.py``` uses PyTorch to perform batched forward passes for all the bird simultaneously
* ```game_objects.py``` contains all the logic behind the Bird and Pipe class that appear on the screen when the program is running
* ```ui.py``` handles the on-screen statistics display and UI rendering
* ```plotter.py``` handles the logic for generating live graphs using Matplotlib backend
* ```debug.py``` was generated using AI because I needed a fast and short script for testing the PyTorch and GPU availability
* ```data_logs/``` is where everything log-related is saved in the .csv files

### Tweaking and configuring
* Since open-source should have the main goal of helping others with providing a good base for learning and tweaking, nothing is hardcoded and everything is configurable using the config file.

```python
{
    "name": "Blue", 
    "color": (100, 100, 255), 
    "pop_size": 1000,          # Number of agents per generation
    "mutation_rate": 0.2,      # Probability of a gene mutating
    "mutation_power": 1.0,     # Strength of the mutation
    "elitism": 20              # Number of top agents kept unchanged
}
```

### Logging
* Simple CSV generation based on simulation ID (```data_logs/sim_{id}.csv```) that tracks generation number, max score per tribe and wins per tribe

---
### Project made by me, just for the thrill of it.