import pygame, random, sys

pygame.init()
CELL = 24
MAP = [
"XXXXXXXXXXXXXXXXXXXXX",
"X..........X..........X",
"X.XXX.XXXX.X.XXXX.XXX.X",
"X.X...X..........X...X.X",
"X.X.XXX.XX.XX.XXX.X.X",
"X.......X....X.......X",
"X.XXX.X.XXXXXX.X.XXX.X",
"X...X.X....G.....X...X",
"XXX.X.XXXX.XX.XXXX.X.XXX",
"X.....X..G...G..X.....X",
"X.XXX.X.XXXXXX.X.XXX.X",
"X.......X....X.......X",
"X.X.XXX.XX.XX.XXX.X.X",
"X.X...X....P.....X...X.X",
"X.XXX.XXXX.X.XXXX.XXX.X",
"X..........X..........X",
"XXXXXXXXXXXXXXXXXXXXX",
]
# Normalize row lengths (pad shorter rows with walls) so grid is rectangular
WIDTH_CELLS = max(len(r) for r in MAP)
MAP = [r.ljust(WIDTH_CELLS, "X") for r in MAP]
ROWS, COLS = len(MAP), WIDTH_CELLS
SCREEN_W, SCREEN_H = COLS * CELL, ROWS * CELL + 40

screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("Pac-Man")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 28)

BLACK, WHITE, YELLOW, BLUE, RED, PINK, CYAN = (
    (0,0,0),(255,255,255),(255,255,0),(30,30,150),(255,0,0),(255,150,200),(0,255,255)
)

walls = set()
pellets = set()
player_start = (1, 1)
ghost_starts = []

# Parse grid: build wall/pellet sets and record start positions
for r, row in enumerate(MAP):
    for c, ch in enumerate(row):
        if ch == "X":
            walls.add((c, r))
        elif ch == ".":
            pellets.add((c, r))
        elif ch == "P":
            player_start = (c, r)
        elif ch == "G":
            ghost_starts.append((c, r))

DIRS = {"UP": (0,-1), "DOWN": (0,1), "LEFT": (-1,0), "RIGHT": (1,0)}

def valid(cell):
    return cell not in walls and 0 <= cell[0] < COLS and 0 <= cell[1] < ROWS

class Entity:
    def __init__(self, cell, color):
        self.cell = cell          # current grid cell
        self.color = color
        self.dir = (0, 0)

    def pos(self):
        return (self.cell[0]*CELL + CELL//2, self.cell[1]*CELL + CELL//2)

class PacMan(Entity):
    def __init__(self, cell):
        super().__init__(cell, YELLOW)
        self.next_dir = (0, 0)
        self.mouth = 0

    def try_move(self):
        # Prefer queued next_dir if it leads to a valid cell, else continue current dir
        nxt = (self.cell[0]+self.next_dir[0], self.cell[1]+self.next_dir[1])
        if valid(nxt):
            self.dir = self.next_dir
        cont = (self.cell[0]+self.dir[0], self.cell[1]+self.dir[1])
        if valid(cont):
            self.cell = cont

    def draw(self, surf):
        x, y = self.pos()
        self.mouth = (self.mouth + 1) % 20
        angle = abs(self.mouth - 10) * 3
        pygame.draw.circle(surf, self.color, (x, y), CELL//2 - 2)
        if angle > 2:
            # Draw a black wedge as the mouth, oriented by current direction
            mid = (x, y)
            ang_map = {(1,0):0, (-1,0):180, (0,-1):90, (0,1):270, (0,0):0}
            base = ang_map.get(self.dir, 0)
            import math
            p1 = (x + (CELL) * math.cos(math.radians(base+angle)),
                  y - (CELL) * math.sin(math.radians(base+angle)))
            p2 = (x + (CELL) * math.cos(math.radians(base-angle)),
                  y - (CELL) * math.sin(math.radians(base-angle)))
            pygame.draw.polygon(surf, BLACK, [mid, p1, p2])

class Ghost(Entity):
    def __init__(self, cell, color):
        super().__init__(cell, color)
        self.dir = random.choice(list(DIRS.values()))

    def move(self):
        # At intersections (or dead ends) pick a random valid direction, avoiding reversal when possible
        options = []
        for d in DIRS.values():
            nxt = (self.cell[0]+d[0], self.cell[1]+d[1])
            if valid(nxt) and d != (-self.dir[0], -self.dir[1]):
                options.append(d)
        if not options:
            options = [d for d in DIRS.values() if valid((self.cell[0]+d[0], self.cell[1]+d[1]))]
        if not options:
            return
        cont = (self.cell[0]+self.dir[0], self.cell[1]+self.dir[1])
        # Randomly re-decide direction each step with some chance, or forced if blocked
        if self.dir not in options or random.random() < 0.15:
            self.dir = random.choice(options)
        nxt = (self.cell[0]+self.dir[0], self.cell[1]+self.dir[1])
        if valid(nxt):
            self.cell = nxt

    def draw(self, surf):
        x, y = self.pos()
        r = CELL//2 - 2
        pygame.draw.circle(surf, self.color, (x, y - 2), r)
        pygame.draw.rect(surf, self.color, (x-r, y-2, r*2, r+2))
        pygame.draw.circle(surf, WHITE, (x-6, y-4), 4)
        pygame.draw.circle(surf, WHITE, (x+6, y-4), 4)
        pygame.draw.circle(surf, BLACK, (x-6, y-4), 2)
        pygame.draw.circle(surf, BLACK, (x+6, y-4), 2)

pacman = PacMan(player_start)
ghost_colors = [RED, PINK, CYAN]
ghosts = [Ghost(pos, ghost_colors[i % 3]) for i, pos in enumerate(ghost_starts)]
score = 0
MOVE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(MOVE_EVENT, 150)  # tick rate for grid-based movement

def draw_maze(surf):
    for (c, r) in walls:
        pygame.draw.rect(surf, BLUE, (c*CELL, r*CELL, CELL, CELL))
    for (c, r) in pellets:
        pygame.draw.circle(surf, WHITE, (c*CELL+CELL//2, r*CELL+CELL//2), 3)

def end_screen(text):
    msg = font.render(text, True, WHITE)
    screen.blit(msg, (SCREEN_W//2 - msg.get_width()//2, SCREEN_H//2 - 20))
    pygame.display.flip()
    pygame.time.wait(3000)
    pygame.quit()
    sys.exit()

running = True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP: pacman.next_dir = DIRS["UP"]
            elif event.key == pygame.K_DOWN: pacman.next_dir = DIRS["DOWN"]
            elif event.key == pygame.K_LEFT: pacman.next_dir = DIRS["LEFT"]
            elif event.key == pygame.K_RIGHT: pacman.next_dir = DIRS["RIGHT"]
        elif event.type == MOVE_EVENT:
            pacman.try_move()
            for g in ghosts:
                g.move()

    # Pellet collision
    if pacman.cell in pellets:
        pellets.remove(pacman.cell)
        score += 10

    # Ghost collision (loss)
    for g in ghosts:
        if g.cell == pacman.cell:
            screen.fill(BLACK)
            draw_maze(screen)
            end_screen("Game Over")

    # Win condition
    if not pellets:
        screen.fill(BLACK)
        draw_maze(screen)
        end_screen("You Win!")

    screen.fill(BLACK)
    draw_maze(screen)
    pacman.draw(screen)
    for g in ghosts:
        g.draw(screen)
    score_surf = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_surf, (10, SCREEN_H - 35))
    pygame.display.flip()

pygame.quit()