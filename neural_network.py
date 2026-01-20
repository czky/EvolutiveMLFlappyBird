import torch
import numpy as np
from config import *

class PopulationBrain:
    def __init__(self, pop_size, w1=None, w2=None, b1=None, b2=None):
        self.pop_size = pop_size
        
        if w1 is not None:
            self.w1 = w1.to(DEVICE)
            self.w2 = w2.to(DEVICE)
            self.b1 = b1.to(DEVICE)
            self.b2 = b2.to(DEVICE)
        else:
            self.w1 = torch.rand((pop_size, INPUT_SIZE, HIDDEN_SIZE), device=DEVICE) * 2 - 1
            self.w2 = torch.rand((pop_size, HIDDEN_SIZE, OUTPUT_SIZE), device=DEVICE) * 2 - 1
            self.b1 = torch.rand((pop_size, 1, HIDDEN_SIZE), device=DEVICE) * 2 - 1
            self.b2 = torch.rand((pop_size, 1, OUTPUT_SIZE), device=DEVICE) * 2 - 1

    def forward(self, inputs_numpy):
        
        with torch.inference_mode():
            x = torch.tensor(inputs_numpy, dtype=torch.float32, device=DEVICE).unsqueeze(1)
            z1 = torch.bmm(x, self.w1) + self.b1
            a1 = torch.relu(z1)
            z2 = torch.bmm(a1, self.w2) + self.b2
            a2 = torch.sigmoid(z2)
            return a2.squeeze(1).cpu().numpy()

    def get_genes(self, index):
        return {
            'w1': self.w1[index].clone(), 'w2': self.w2[index].clone(),
            'b1': self.b1[index].clone(), 'b2': self.b2[index].clone()
        }

    def set_genes(self, index, genes):
        self.w1[index] = genes['w1']
        self.w2[index] = genes['w2']
        self.b1[index] = genes['b1']
        self.b2[index] = genes['b2']

    def mutate(self, rate, power):
        for param in [self.w1, self.w2, self.b1, self.b2]:
            mask = torch.rand(param.shape, device=DEVICE) < rate
            noise = torch.randn(param.shape, device=DEVICE) * power
            param.add_(mask * noise)
