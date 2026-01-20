import pygame
from config import *

class StatsDisplay:
    def __init__(self):
        self.header_font = pygame.font.SysFont("Verdana", 22, bold=True)
        self.sub_font = pygame.font.SysFont("Verdana", 16, bold=True)
        self.body_font = pygame.font.SysFont("Consolas", 14)
        self.small_font = pygame.font.SysFont("Arial", 10)
        self.credit_font = pygame.font.SysFont("Arial", 9, italic=True)

        self.panel_x = GAME_AREA_WIDTH
        self.panel_w = WIDTH - GAME_AREA_WIDTH
        self.padding = 20

    def draw_progress_bar(self, screen, x, y, width, height, current, maximum, color):
        pygame.draw.rect(screen, (200, 200, 200), (x, y, width, height), border_radius=4)
        
        ratio = min(current / maximum, 1.0) if maximum > 0 else 0
        pygame.draw.rect(screen, color, (x, y, width * ratio, height), border_radius=4)
        
        pygame.draw.rect(screen, (50, 50, 50), (x, y, width, height), 1, border_radius=4)

    def draw(self, screen, universes, turbo_mode, view_index):
        pygame.draw.rect(screen, (245, 245, 245), (self.panel_x, 0, self.panel_w, HEIGHT))
        pygame.draw.line(screen, (50, 50, 50), (self.panel_x, 0), (self.panel_x, HEIGHT), 2)

        x = self.panel_x + self.padding
        y = 20
        w = self.panel_w - (2 * self.padding)

        title = self.header_font.render("NEURO-EVOLUTION SIM", True, (20, 20, 20))
        screen.blit(title, (x, y))
        y += 35

        status_text = ">> TURBO MODE (MAX SPEED)" if turbo_mode else ">> NORMAL SPEED (1x)"
        status_color = (200, 0, 0) if turbo_mode else (0, 120, 0)
        screen.blit(self.sub_font.render(status_text, True, status_color), (x, y))
        y += 25
        
        device_str = "GPU (ROCm)" if DEVICE.type == 'cuda' else "CPU"
        screen.blit(self.body_font.render(f"Device: {device_str}", True, (80,80,80)), (x,y))
        y += 20
        
        uni_text = f"Watching Universe: {view_index + 1} / {len(universes)}"
        screen.blit(self.sub_font.render(uni_text, True, (0, 0, 0)), (x, y))
        y += 30
        
        goal_text = f"Goal: {TARGET_WINS} Wins | Score Limit: {WIN_SCORE}"
        screen.blit(self.body_font.render(goal_text, True, (80, 80, 80)), (x, y))
        
        y += 30
        pygame.draw.line(screen, (200, 200, 200), (x, y), (x + w, y), 1)
        y += 15

        
        
        tribe_stats = []
        for i in range(len(TRIBES)):
            tribe_stats.append({
                'config': TRIBES[i],
                'total_wins': 0,
                'alive': 0,
                'best_score': 0
            })
            
        for uni in universes:
            for i, pop in enumerate(uni.populations):
                tribe_stats[i]['total_wins'] += pop.wins
                
        current_pops = universes[view_index].populations
        for i, pop in enumerate(current_pops):
            tribe_stats[i]['alive'] = sum(1 for b in pop.birds if b.alive)
            current_max = max([b.score for b in pop.birds], default=0)
            tribe_stats[i]['best_score'] = max(current_max, pop.best_score)

        sorted_stats = sorted(tribe_stats, key=lambda s: (s['total_wins'], s['best_score']), reverse=True)

        for stats in sorted_stats:
            color = stats['config']['color']
            name_surf = self.sub_font.render(stats['config']['name'].upper(), True, color)
            screen.blit(name_surf, (x, y))
            wins_surf = self.sub_font.render(f"{stats['total_wins']} WINS", True, (0, 0, 0))
            screen.blit(wins_surf, (x + w - wins_surf.get_width(), y))
            y += 22

            self.draw_progress_bar(screen, x, y, w, 8, stats['total_wins'], TARGET_WINS, color)
            y += 15

            stats_str = f"Alive: {stats['alive']} | Best Score: {stats['best_score']}"
            screen.blit(self.body_font.render(stats_str, True, (60, 60, 60)), (x, y))
            y += 40
        
        y_bottom = HEIGHT - 80
        screen.blit(self.small_font.render("CONTROLS:", True, (100, 100, 100)), (x, y_bottom))
        screen.blit(self.small_font.render("[SPACE] Toggle Turbo Speed", True, (0, 0, 0)), (x, y_bottom + 15))
        screen.blit(self.small_font.render("[ARROWS] Switch Universe View", True, (0, 0, 0)), (x, y_bottom + 30))

        credits = [
            "Project by:",
            "Thomas-Andrei Zareczky"
        ]
        
        cy = HEIGHT - (len(credits) * 10) - 10
        for line in credits:
            txt = self.credit_font.render(line, True, (150, 150, 150))
            text_rect = txt.get_rect(bottomright=(WIDTH - 10, cy))
            screen.blit(txt, text_rect)
            cy += 10
