import pygame
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.backends.backend_agg as agg
from config import *

matplotlib.use("Agg")

class LivePlotter:
    def __init__(self, width, height, tribes_config):
        self.width = width
        self.height = height
        self.tribes_config = tribes_config
        
        self.fig = plt.figure(figsize=(width/100, height/100), dpi=100)
        self.ax = self.fig.add_subplot(111)
        
        self.fig.patch.set_facecolor('#f5f5f5') 
        self.ax.set_facecolor('#ffffff')        
        
        self.canvas = agg.FigureCanvasAgg(self.fig)

    def update_and_draw(self, screen, universes):
        self.ax.clear()
                
        tribe_names = [t['name'] for t in self.tribes_config]
        
        colors = [tuple(c/255 for c in t['color']) for t in self.tribes_config]
        
        total_wins = [0] * len(self.tribes_config)
        
        for uni in universes:
            for i, pop in enumerate(uni.populations):
                total_wins[i] += pop.wins
        
        bars = self.ax.bar(tribe_names, total_wins, color=colors, edgecolor='black', alpha=0.8)
        
        self.ax.set_title(f"TOTAL WINS ACROSS {len(universes)} PARALLEL UNIVERSES", fontsize=14, fontweight='bold', pad=20)
        self.ax.set_ylabel("Total Wins", fontsize=12)
        self.ax.set_xlabel("Tribe Name", fontsize=12)
    
        self.ax.yaxis.grid(True, linestyle='--', alpha=0.3)
        self.ax.set_axisbelow(True)
        
        max_val = max(total_wins) if total_wins else 0
        self.ax.set_ylim(0, max_val + max(5, max_val * 0.2)) 

        for bar in bars:
            height = bar.get_height()
            self.ax.text(
                bar.get_x() + bar.get_width()/2., 
                height + 0.5,
                f'{int(height)}',
                ha='center', va='bottom', fontweight='bold', fontsize=12
            )

        self.canvas.draw()
        renderer = self.canvas.get_renderer()
        raw_data = renderer.buffer_rgba().tobytes()
        size = self.canvas.get_width_height()

        surf = pygame.image.fromstring(raw_data, size, "RGBA")
        screen.blit(surf, (0, 0))
