import pygame
import random
from config import *

class Bird:
    def __init__(self, color, index):
        self.index = index 
        self.x = 100
        self.y = HEIGHT // 2
        self.vel = 0
        self.gravity = 0.6
        self.lift = -10
        self.width = 30
        self.height = 30
        self.alive = True
        self.score = 0
        self.color = color 
        
        self.cached_inputs = [0, 0, 0, 0]

    def prepare_inputs(self, pipes):
        if not self.alive:
            self.cached_inputs = [0, 0, 0, 0]
            return

        closest = None
        min_dist = float('inf') 
        
        for p in pipes:
            dist = (p.x + p.width) - self.x
            if 0 < dist < min_dist:
                min_dist = dist
                closest = p
        
        if closest:
            self.cached_inputs = [
                self.y / HEIGHT,
                self.vel / 20,
                closest.x / WIDTH,
                (closest.top_height + PIPE_GAP) / HEIGHT
            ]
        else:
            self.cached_inputs = [0.5, 0, 1, 0.5] 

    def jump(self):
        self.vel = self.lift

    def update(self):
        if not self.alive: return
        
        self.vel += self.gravity
        self.y += self.vel
        self.score += 1
        
        if self.y > HEIGHT or self.y < 0:
            self.alive = False

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, (0,0,0), (self.x, self.y, self.width, self.height), 1)

class Pipe:
    def __init__(self):
        self.x = GAME_AREA_WIDTH 
        self.width = 70
        self.gap = max(PIPE_GAP, 160) 
        
        min_pipe_height = 80
        max_pipe_height = HEIGHT - self.gap - min_pipe_height
        
        if max_pipe_height < min_pipe_height:
            self.top_height = (HEIGHT - self.gap) // 2
        else:
            self.top_height = random.randint(min_pipe_height, max_pipe_height)

    def update(self):
        self.x -= PIPE_SPEED

    def draw(self, screen):
        pygame.draw.rect(screen, (200, 50, 50), (self.x, 0, self.width, self.top_height))
        pygame.draw.rect(screen, (0, 0, 0), (self.x, 0, self.width, self.top_height), 2)
        
        bottom_y = self.top_height + self.gap
        bottom_height = HEIGHT - bottom_y
        
        pygame.draw.rect(screen, (200, 50, 50), (self.x, bottom_y, self.width, bottom_height))
        pygame.draw.rect(screen, (0, 0, 0), (self.x, bottom_y, self.width, bottom_height), 2)

    def collide(self, bird):
        bx, by, bw, bh = bird.x, bird.y, bird.width, bird.height
        if self.x < bx + bw and self.x + self.width > bx:
            if by < self.top_height or by + bh > self.top_height + self.gap:
                return True
        return False
