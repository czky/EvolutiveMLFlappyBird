import numpy as np
import random
import torch
from config import *
from neural_network import PopulationBrain
from game_objects import Bird

class GeneticPopulation:
    def __init__(self, tribe_config):
        self.config = tribe_config
        self.generation = 1
        self.best_score = 0
        self.wins = 0
        self.pop_size = self.config['pop_size']
        self.birds = [Bird(self.config['color'], i) for i in range(self.pop_size)]
        self.brain = PopulationBrain(self.pop_size)

    def update_all_birds(self, pipes):
        alive_indices = []
        inputs_list = []

        
        for i, bird in enumerate(self.birds):
            if bird.alive:
                bird.prepare_inputs(pipes)
                alive_indices.append(i)
                inputs_list.append(bird.cached_inputs)
        
        if not alive_indices:
            return

        inputs_np = np.array(inputs_list, dtype=np.float32)

        full_inputs = np.zeros((self.pop_size, 4), dtype=np.float32)
        full_inputs[alive_indices] = inputs_np

        outputs = self.brain.forward(full_inputs) 

        for idx in alive_indices:
            if outputs[idx][0] > 0.5:
                self.birds[idx].jump()

        for b in self.birds:
            b.update()

    def next_generation(self):
        sorted_indices = sorted(range(self.pop_size), key=lambda k: self.birds[k].score, reverse=True)
        self.best_score = self.birds[sorted_indices[0]].score

        old_genes = [self.brain.get_genes(i) for i in range(self.pop_size)]
        
        new_w1 = []
        new_w2 = []
        new_b1 = []
        new_b2 = []

        def add_genes(g):
            new_w1.append(g['w1'])
            new_w2.append(g['w2'])
            new_b1.append(g['b1'])
            new_b2.append(g['b2'])

        for i in range(self.config['elitism']):
            idx = sorted_indices[i]
            add_genes(old_genes[idx])

        parent_pool = sorted_indices[:int(self.pop_size * 0.5)]
        
        while len(new_w1) < self.pop_size:
            p1_idx = random.choice(parent_pool)
            p2_idx = random.choice(parent_pool)

            g1 = old_genes[p1_idx]
            g2 = old_genes[p2_idx]
            
            child = {}
            for k in ['w1', 'w2', 'b1', 'b2']:
                mask = torch.rand(g1[k].shape, device=DEVICE) > 0.5
                child[k] = torch.where(mask, g1[k], g2[k])
            
            add_genes(child)

        final_w1 = torch.stack(new_w1)
        final_w2 = torch.stack(new_w2)
        final_b1 = torch.stack(new_b1)
        final_b2 = torch.stack(new_b2)

        self.brain = PopulationBrain(self.pop_size, final_w1, final_w2, final_b1, final_b2)

        self.brain.mutate(self.config['mutation_rate'], self.config['mutation_power'])

        self.birds = [Bird(self.config['color'], i) for i in range(self.pop_size)]
        self.generation += 1
