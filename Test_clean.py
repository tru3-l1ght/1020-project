import pygame
import random
import json
from sys import exit
import math

pygame.init()
screen = pygame.display.set_mode((1900,1000))
pygame.display.set_caption("Truck Game")
clock = pygame.time.Clock()
font_large = pygame.font.Font(None, 120)
font_med = pygame.font.Font(None, 70)
font_small = pygame.font.Font(None, 50)

# ------------------ HIGHSCORE STORAGE ------------------
HIGHSCORE_FILE = "highscores.json"

def load_highscores():
    try:
        with open(HIGHSCORE_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_highscores(data):
    with open(HIGHSCORE_FILE, 'w') as f:
        json.dump(data, f)

highscores = load_highscores()

# ------------------ SPAWN FUNCTION ------------------
def spawn_non_overlapping(rect_list, img):

    w, h = img.get_width(), img.get_height()
    for _ in range(5000):
        x = random.randint(0, 1900 - w)
        y = random.randint(0, 1000 - h)
        r = pygame.Rect(x, y, w, h)
        if not any(r.colliderect(other) for other in rect_list):
            return r
    return pygame.Rect(0, 0, w, h)

# ------------------ COUNTDOWN ------------------
def countdown(draw_world):
    start = pygame.time.get_ticks()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); exit()

        remaining = 3 - int((pygame.time.get_ticks() - start) / 1000)
        if remaining <= 0:
            return

        draw_world()
        txt = font_large.render(str(remaining), True, "white")
        screen.blit(txt, txt.get_rect(center=(950,500)))
        pygame.display.update()
        clock.tick(60)

# ------------------ IMAGES ------------------
truck_img = pygame.image.load('images/truck.png').convert_alpha()
truck_img = pygame.transform.scale(truck_img, (int(truck_img.get_width()*0.1), int(truck_img.get_height()*0.1)))

# monsters (single-player)
monster_img = pygame.transform.scale(pygame.image.load('images/bullet.png').convert_alpha(), (50,50))
monster2_img = pygame.transform.scale(pygame.image.load('images/bullet.png').convert_alpha(), (50,50))

goal_img = pygame.image.load('images/green.jpg').convert_alpha()

easy_btn = pygame.transform.scale(pygame.image.load('images/ez_lvl.png').convert_alpha(), (300,300))
med_btn = pygame.transform.scale(pygame.image.load('images/mdm_lvl.png').convert_alpha(), (300,300))
hard_btn = pygame.transform.scale(pygame.image.load('images/hrd_lvl.png').convert_alpha(), (300,300))

bullet_img = pygame.image.load('images/gun.png').convert_alpha()
bullet_img = pygame.transform.scale(bullet_img, (20, 20))


BULLET_SPEED = 15  # px per frame
BULLET_SIZE = 20

# ------------------ USERNAME INPUT ------------------
def get_username():
    name = ""
    while True:
        screen.fill("black")
        txt = font_med.render("Enter Username (max 12):", True, "white")
        screen.blit(txt, (600,300))
        box = font_med.render(name, True, "cyan")
        screen.blit(box, (600,450))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and len(name) > 0:
                    return name
                if event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif len(name) < 12 and event.unicode.isprintable():
                    name += event.unicode

        pygame.display.update()
        clock.tick(60)

# ------------------ HIGHSCORE SCREEN ------------------
def show_highscores():
    global highscores

    back_rect = pygame.Rect(1600, 850, 250, 80)
    reset_rect = pygame.Rect(1600, 750, 250, 80)

    while True:
        screen.fill("purple")
        title = font_large.render("Top 5 Highscores", True, "white")
        screen.blit(title, (600,100))

        hs_sorted = sorted(highscores, key=lambda x: x['score'])[:5]

        y = 250
        for row in hs_sorted:
            line = font_med.render(f"{row['name']} - {row['score']:.2f}s", True, "yellow")
            screen.blit(line, (600, y))
            y += 80

        pygame.draw.rect(screen, (100,0,0), reset_rect)
        reset_txt = font_small.render("Reset Scores", True, "white")
        screen.blit(reset_txt, (reset_rect.x+30, reset_rect.y+20))

        pygame.draw.rect(screen, (50,50,50), back_rect)
        back_txt = font_small.render("Back", True, "white")
        screen.blit(back_txt, (back_rect.x+70, back_rect.y+20))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if back_rect.collidepoint(event.pos):
                    return
                if reset_rect.collidepoint(event.pos):
                    highscores = []
                    save_highscores(highscores)

        pygame.display.update()
        clock.tick(60)

# ------------------ MAIN MENU ------------------
def main_menu(username):
    easy_rect = easy_btn.get_rect(center=(650,500))
    med_rect  = med_btn.get_rect(center=(950,500))
    hard_rect = hard_btn.get_rect(center=(1250,500))

    hs_rect = pygame.Rect(1600, 850, 250, 80)
    change_user_rect = pygame.Rect(1600, 750, 250, 80)
    # multiplayer button bottom-middle
    mp_rect = pygame.Rect((950 - 350//2), 850, 350, 100)

    while True:
        screen.fill("purple")

        name_display = font_small.render(f"User: {username}", True, "white")
        screen.blit(name_display, (20,20))

        screen.blit(easy_btn, easy_rect)
        screen.blit(med_btn,  med_rect)
        screen.blit(hard_btn, hard_rect)

        pygame.draw.rect(screen, (60,60,60), hs_rect)
        htxt = font_small.render("High Scores", True, "white")
        screen.blit(htxt, (hs_rect.x+40, hs_rect.y+20))

        pygame.draw.rect(screen, (30,30,30), change_user_rect)
        ctxt = font_small.render("Change User", True, "white")
        text_rect = ctxt.get_rect(center=change_user_rect.center)
        screen.blit(ctxt, text_rect)

        # multiplayer button
        pygame.draw.rect(screen, (100, 100, 100), mp_rect)
        multi_txt = font_small.render("MULTIPLAYER", True, "white")
        multi_text_rect = multi_txt.get_rect(center=mp_rect.center)
        screen.blit(multi_txt, multi_text_rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if easy_rect.collidepoint(event.pos): return ("PLAY", 1)
                if med_rect.collidepoint(event.pos):  return ("PLAY", 2)
                if hard_rect.collidepoint(event.pos): return ("PLAY", 3)
                if hs_rect.collidepoint(event.pos):   show_highscores()
                if change_user_rect.collidepoint(event.pos):
                    return ("CHANGE_USER", None)
                if mp_rect.collidepoint(event.pos):
                    return ("MULTIPLAYER", None)

        pygame.display.update()
        clock.tick(60)

# ------------------ LEVELS (UPDATED with shooting) ------------------
def play_level(level):

    used = []

    # spawn truck
    truck_rect = spawn_non_overlapping(used, truck_img); used.append(truck_rect)

    # spawn monsters depending on level
    monsters = []  # list of dicts: {'rect': Rect, 'img': Surface, 'hp': int, 'center': [x,y]}
    if level >= 1:
        m1 = spawn_non_overlapping(used, monster_img); monsters.append({'rect': m1, 'img': monster_img, 'hp': 3, 'center': list(m1.center)}); used.append(m1)
    if level >= 2:
        m2 = spawn_non_overlapping(used, monster2_img); monsters.append({'rect': m2, 'img': monster2_img, 'hp': 3, 'center': list(m2.center)}); used.append(m2)
    if level >= 3:
        m3 = spawn_non_overlapping(used, monster2_img); monsters.append({'rect': m3, 'img': monster2_img, 'hp': 3, 'center': list(m3.center)}); used.append(m3)

    # spawn goal
    goal_rect = spawn_non_overlapping(used, goal_img); used.append(goal_rect)

    # obstacles only for hard level
    obstacles = []  # each: (surface, rect)
    if level == 3:
        # spawn 3 obstacles (you can change number)
        for _ in range(3):
            ow = random.randint(150, 350)
            oh = random.randint(80, 200)
            surf = pygame.Surface((ow, oh))
            surf.fill((120, 120, 120))
            rect = spawn_non_overlapping(used, surf)
            obstacles.append((surf, rect))
            used.append(rect)

    # bullets list: each bullet is dict {'rect':Rect, 'vel':[vx,vy], 'surf':Surface}
    bullets = []

    # initial positions
    x, y = truck_rect.center

    # draw_world used for countdown (shows everything including obstacles)
    def draw_world():
        screen.fill("blue")
        # truck at current spawn (not moving during countdown)
        screen.blit(truck_img, truck_img.get_rect(center=(x, y)))
        for m in monsters:
            cx, cy = m['center']
            screen.blit(m['img'], m['img'].get_rect(center=(cx, cy)))
        # draw obstacles if any
        for surf, orect in obstacles:
            screen.blit(surf, orect)
        screen.blit(goal_img, goal_rect)

    # countdown (player sees spawn locations + obstacles)
    countdown(draw_world)

    start = pygame.time.get_ticks()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # left click -> shoot
                    mx, my = pygame.mouse.get_pos()
                    # spawn bullet at truck center
                    bx, by = int(x), int(y)
                    dx = mx - bx
                    dy = my - by
                    dist = math.hypot(dx, dy)
                    if dist == 0:
                        vx, vy = 0, -BULLET_SPEED
                    else:
                        vx = dx / dist * BULLET_SPEED
                        vy = dy / dist * BULLET_SPEED
                    bsurf = bullet_img
                    brect = bsurf.get_rect(center=(bx, by))
                    bullets.append({'rect': brect, 'vel': [vx, vy], 'surf': bsurf})

        # --- PLAYER INPUT + MOVE (with blocking) ---
        keys = pygame.key.get_pressed()
        old_x, old_y = x, y  # save previous position
        if keys[pygame.K_w]: y -= 10
        if keys[pygame.K_s]: y += 10
        if keys[pygame.K_a]: x -= 10
        if keys[pygame.K_d]: x += 10

        # keep inside screen bounds
        x = max(0, min(1900, x))
        y = max(0, min(1000, y))

        # temp truck rect for collision checks
        truck_rect = truck_img.get_rect(center=(x, y))

        # if player collides with any obstacle, revert
        collided_obstacle = False
        for surf, orect in obstacles:
            if truck_rect.colliderect(orect):
                x, y = old_x, old_y
                truck_rect = truck_img.get_rect(center=(x, y))
                collided_obstacle = True
                break

        # --- BULLET UPDATES ---
        # move bullets, check offscreen, check collision with obstacles and monsters
        new_bullets = []
        for b in bullets:
            b['rect'].x += b['vel'][0]
            b['rect'].y += b['vel'][1]

            # offscreen check
            if (b['rect'].right < 0 or b['rect'].left > 1900 or
                b['rect'].bottom < 0 or b['rect'].top > 1000):
                continue  # drop bullet

            # check collision with obstacles -> bullet destroyed
            hit_obstacle = False
            for surf, orect in obstacles:
                if b['rect'].colliderect(orect):
                    hit_obstacle = True
                    break
            if hit_obstacle:
                continue

            # check collision with monsters
            hit_monster = False
            for mi, m in enumerate(monsters):
                mrect = m['img'].get_rect(center=tuple(m['center']))
                if b['rect'].colliderect(mrect):
                    # damage monster
                    m['hp'] -= 1
                    hit_monster = True
                    # if hp <= 0 remove monster
                    if m['hp'] <= 0:
                        # remove monster and continue
                        del monsters[mi]
                    break
            if hit_monster:
                # bullet consumed on hit
                continue

            # otherwise keep bullet
            new_bullets.append(b)
        bullets = new_bullets

        # --- MONSTER MOVEMENT (chase) with obstacle blocking ---
        for i in range(len(monsters)):
            cx, cy = monsters[i]['center']
            old_cx, old_cy = cx, cy

            # simple chase toward player center
            if cx > x: cx -= 3
            else: cx += 3
            if cy > y: cy -= 3
            else: cy += 3

            # monster rect to test collisions with obstacles
            mimg = monsters[i]['img']
            mrect = mimg.get_rect(center=(cx, cy))

            blocked = False
            for surf, orect in obstacles:
                if mrect.colliderect(orect):
                    # undo movement if it hits an obstacle
                    cx, cy = old_cx, old_cy
                    blocked = True
                    break

            monsters[i]['center'] = [cx, cy]

        # --- COLLISIONS & DRAWING ---
        truck_rect = truck_img.get_rect(center=(x, y))

        screen.fill("blue")
        # draw truck
        screen.blit(truck_img, truck_rect)

        # draw monsters and check collision with player
        died = False
        for m in monsters:
            cx, cy = m['center']
            mrect = m['img'].get_rect(center=(cx, cy))
            screen.blit(m['img'], mrect)
            if truck_rect.colliderect(mrect):
                # player died
                died = True
                break
        if died:
            return None

        # draw obstacles
        for surf, orect in obstacles:
            screen.blit(surf, orect)

        # draw goal and check win
        screen.blit(goal_img, goal_rect)
        if truck_rect.colliderect(goal_rect):
            end = pygame.time.get_ticks()
            return (end - start)/1000

        # draw bullets on top
        for b in bullets:
            screen.blit(b['surf'], b['rect'])

        pygame.display.update()
        clock.tick(60)

# ------------------ MULTIPLAYER MODE ------------------
def play_multiplayer():

    used = []

    # spawn both trucks non-overlapping
    truck1_rect = spawn_non_overlapping(used, truck_img); used.append(truck1_rect)
    truck2_rect = spawn_non_overlapping(used, truck_img); used.append(truck2_rect)

    # spawn obstacles (like hard level) so the map is interesting
    obstacles = []
    for _ in range(3):
        ow = random.randint(150, 350)
        oh = random.randint(80, 200)
        surf = pygame.Surface((ow, oh))
        surf.fill((120, 120, 120))
        rect = spawn_non_overlapping(used, surf)
        obstacles.append((surf, rect))
        used.append(rect)

    # players' states
    p1 = {'center': list(truck1_rect.center), 'hp': 3}
    p2 = {'center': list(truck2_rect.center), 'hp': 3, 'last_dir': (0, -1)}  # last_dir default up

    # bullets list: each bullet has owner: 1 or 2
    bullets = []  # {'rect', 'vel', 'surf', 'owner'}

    # draw_world for countdown
    def draw_world_mp():
        screen.fill("blue")
        # trucks
        screen.blit(truck_img, truck_img.get_rect(center=tuple(p1['center'])))
        screen.blit(truck_img, truck_img.get_rect(center=tuple(p2['center'])))
        # obstacles
        for surf, orect in obstacles:
            screen.blit(surf, orect)

    countdown(draw_world_mp)

    # game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()

            # P1 shooting with mouse
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = pygame.mouse.get_pos()
                bx, by = int(p1['center'][0]), int(p1['center'][1])
                dx = mx - bx
                dy = my - by
                dist = math.hypot(dx, dy)
                if dist == 0:
                    vx, vy = 0, -BULLET_SPEED
                else:
                    vx = dx / dist * BULLET_SPEED
                    vy = dy / dist * BULLET_SPEED
                brect = bullet_img.get_rect(center=(bx, by))
                bullets.append({'rect': brect, 'vel': [vx, vy], 'surf': bullet_img, 'owner': 1})

            # P2 shooting with SPACE: direction from last_dir
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                ld = p2['last_dir']
                if ld == (0,0):
                    continue
                # spawn at p2 center
                bx, by = int(p2['center'][0]), int(p2['center'][1])
                vx = ld[0] * BULLET_SPEED
                vy = ld[1] * BULLET_SPEED
                brect = bullet_img.get_rect(center=(bx, by))
                bullets.append({'rect': brect, 'vel': [vx, vy], 'surf': bullet_img, 'owner': 2})

        # --- Movement input ---
        keys = pygame.key.get_pressed()
        # P1 WASD
        old1x, old1y = p1['center'][0], p1['center'][1]
        if keys[pygame.K_w]: p1['center'][1] -= 10
        if keys[pygame.K_s]: p1['center'][1] += 10
        if keys[pygame.K_a]: p1['center'][0] -= 10
        if keys[pygame.K_d]: p1['center'][0] += 10
        # keep in bounds
        p1['center'][0] = max(0, min(1900, p1['center'][0]))
        p1['center'][1] = max(0, min(1000, p1['center'][1]))
        # block with obstacles
        t1rect = truck_img.get_rect(center=tuple(p1['center']))
        for surf, orect in obstacles:
            if t1rect.colliderect(orect):
                p1['center'][0], p1['center'][1] = old1x, old1y
                t1rect = truck_img.get_rect(center=tuple(p1['center']))
                break

        # P2 arrow keys & last_dir tracking
        old2x, old2y = p2['center'][0], p2['center'][1]
        moved = False
        # up
        if keys[pygame.K_UP]:
            p2['center'][1] -= 10
            p2['last_dir'] = (0, -1); moved = True
        if keys[pygame.K_DOWN]:
            p2['center'][1] += 10
            p2['last_dir'] = (0, 1); moved = True
        if keys[pygame.K_LEFT]:
            p2['center'][0] -= 10
            p2['last_dir'] = (-1, 0); moved = True
        if keys[pygame.K_RIGHT]:
            p2['center'][0] += 10
            p2['last_dir'] = (1, 0); moved = True

        p2['center'][0] = max(0, min(1900, p2['center'][0]))
        p2['center'][1] = max(0, min(1000, p2['center'][1]))
        t2rect = truck_img.get_rect(center=tuple(p2['center']))
        for surf, orect in obstacles:
            if t2rect.colliderect(orect):
                p2['center'][0], p2['center'][1] = old2x, old2y
                t2rect = truck_img.get_rect(center=tuple(p2['center']))
                break

        # --- Bullet updates (move, handle collisions with obstacles and players) ---
        new_bullets = []
        for b in bullets:
            b['rect'].x += b['vel'][0]
            b['rect'].y += b['vel'][1]

            # drop if offscreen
            if (b['rect'].right < 0 or b['rect'].left > 1900 or b['rect'].bottom < 0 or b['rect'].top > 1000):
                continue

            # obstacle collision
            hit_obstacle = False
            for surf, orect in obstacles:
                if b['rect'].colliderect(orect):
                    hit_obstacle = True
                    break
            if hit_obstacle:
                continue

            # check hit on players (only if owner != player)
            hit_player = False
            # hit player1?
            if b['owner'] != 1:
                p1rect = truck_img.get_rect(center=tuple(p1['center']))
                if b['rect'].colliderect(p1rect):
                    p1['hp'] -= 1
                    hit_player = True
            # hit player2?
            if not hit_player and b['owner'] != 2:
                p2rect = truck_img.get_rect(center=tuple(p2['center']))
                if b['rect'].colliderect(p2rect):
                    p2['hp'] -= 1
                    hit_player = True

            if hit_player:
                continue  # bullet consumed

            new_bullets.append(b)
        bullets = new_bullets

        # --- Drawing & win-check ---
        screen.fill("blue")
        # draw players
        p1rect = truck_img.get_rect(center=tuple(p1['center']))
        p2rect = truck_img.get_rect(center=tuple(p2['center']))
        screen.blit(truck_img, p1rect)
        screen.blit(truck_img, p2rect)

        # draw obstacles
        for surf, orect in obstacles:
            screen.blit(surf, orect)

        # draw bullets
        for b in bullets:
            screen.blit(b['surf'], b['rect'])

        # draw HP bars
        p1_hp_txt = font_small.render(f"P1 HP: {p1['hp']}", True, (255,255,255))
        p2_hp_txt = font_small.render(f"P2 HP: {p2['hp']}", True, (255,255,255))
        screen.blit(p1_hp_txt, (20, 60))
        screen.blit(p2_hp_txt, (20, 100))

        pygame.display.update()
        clock.tick(60)

        # check for victory
        if p1['hp'] <= 0:
            # player 2 wins
            screen.fill("black")
            msg = font_large.render("PLAYER 2 WINS", True, (200,200,50))
            screen.blit(msg, msg.get_rect(center=(950,500)))
            pygame.display.update()
            pygame.time.delay(2000)
            return

        if p2['hp'] <= 0:
            # player 1 wins
            screen.fill("black")
            msg = font_large.render("PLAYER 1 WINS", True, (50,200,50))
            screen.blit(msg, msg.get_rect(center=(950,500)))
            pygame.display.update()
            pygame.time.delay(2000)
            return

# ------------------ MAIN LOOP ------------------
username = get_username()

while True:
    action, level = main_menu(username)

    if action == "CHANGE_USER":
        username = get_username()
        continue

    if action == "MULTIPLAYER":
        play_multiplayer()
        continue

    result = play_level(level)

    if result is not None:
        highscores.append({"name": username, "score": result})
        save_highscores(highscores)

    screen.fill("black")
    if result is None:
        msg = font_large.render("YOU DIED", True, "red")
    else:
        msg = font_large.render(f"TIME: {result:.2f}s", True, "green")
    screen.blit(msg, msg.get_rect(center=(950,500)))
    pygame.display.update()
    pygame.time.delay(2000)
