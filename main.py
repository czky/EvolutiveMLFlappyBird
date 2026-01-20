
import pygame
import sys
import csv
import os
import shutil
from config import *
from game_objects import Pipe
from evolution import GeneticPopulation
from ui import StatsDisplay

DATA_FOLDER = "data_logs"

def setup_logging():
    if os.path.exists(DATA_FOLDER):
        shutil.rmtree(DATA_FOLDER)
    os.makedirs(DATA_FOLDER)

def log_universe_data(sim_id, generation, populations):
    filename = f"{DATA_FOLDER}/sim_{sim_id}.csv"
    file_exists = os.path.isfile(filename)
    with open(filename, mode='a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            headers = ["Gen"]
            for p in populations: headers.extend([f"{p.config['name']} Max", f"{p.config['name']} Wins"])
            writer.writerow(headers)
        
        row = [generation]
        for p in populations:
            best_score = max([b.score for b in p.birds], default=0)
            row.extend([best_score, p.wins])
        writer.writerow(row)

class Universe:
    def __init__(self, sim_id):
        self.id = sim_id
        self.populations = [GeneticPopulation(cfg) for cfg in TRIBES]
        self.pipes = [Pipe()]

    def update(self):
        
        if len(self.pipes) == 0 or self.pipes[-1].x < GAME_AREA_WIDTH - 400:
            self.pipes.append(Pipe())
        for p in self.pipes: p.update()
        if self.pipes and self.pipes[0].x < -self.pipes[0].width: self.pipes.pop(0)

        all_dead = True
        round_won = False
        
        for pop in self.populations:
            
            if any(b.alive for b in pop.birds):
                all_dead = False
                pop.update_all_birds(self.pipes)
                
                for b in pop.birds:
                    if not b.alive: continue
                    if b.score >= WIN_SCORE:
                        pop.wins += 1
                        round_won = True
                        break 
                    for p in self.pipes:
                        if p.collide(b): b.alive = False
            if round_won: break

        if all_dead or round_won:
            gen = self.populations[0].generation
            log_universe_data(self.id, gen, self.populations)
            for pop in self.populations: pop.next_generation()
            self.pipes = [Pipe()]
            
            for pop in self.populations:
                if pop.wins >= TARGET_WINS: return pop.config['name']
        return None

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(f"Evolution Sim | Mode: {DEVICE} | Sims: {NUM_SIMULATIONS}")
    clock = pygame.time.Clock()

    setup_logging()
    universes = [Universe(i) for i in range(NUM_SIMULATIONS)]
    
    stats_ui = StatsDisplay()

    turbo_mode = False
    cycles = 1
    
    view_index = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    turbo_mode = not turbo_mode
                    cycles = 50 if turbo_mode else 1
                    print(f"Turbo: {turbo_mode}")
                
                
                if event.key == pygame.K_RIGHT:
                    view_index = (view_index + 1) % NUM_SIMULATIONS
                if event.key == pygame.K_LEFT:
                    view_index = (view_index - 1) % NUM_SIMULATIONS

        for _ in range(cycles):
            for uni in universes:
                winner = uni.update()
                if winner:
                    print(f"\n Done! \nWinner: {winner} (Universe #{uni.id})")
                    running = False
                    break
            if not running: break

        if not running: break

        screen.fill((255, 255, 255))
        
        current_uni = universes[view_index]
        for p in current_uni.pipes: p.draw(screen)
        for pop in current_uni.populations:
            for b in pop.birds:
                if b.alive: b.draw(screen)
        
        stats_ui.draw(screen, universes, turbo_mode, view_index)

        pygame.display.flip()
        if not turbo_mode: clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
