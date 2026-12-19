import pygame
import random
import math
import time
import json
import os
pygame.init()

# --- ADMOB IDS ZAKO ZA KWELI - USIZIPE MTU MWINGINE! ---
APP_ID = "ca-app-pub-4650048004197228~9813767954"
BANNER_AD_UNIT_ID = "ca-app-pub-4650048004197228/5645779463"
REWARDED_AD_UNIT_ID = "ca-app-pub-4650048004197228/2241207724"
# Hizi namba ndizo mlango. Tukishabadilisha kuwa APK, AdMob itaanza kuweka Ads za kweli hapa.

info = pygame.display.Info()
W = info.current_w
H = info.current_h
if W < 100 or H < 100:
    W, H = 1080, 2400
screen = pygame.display.set_mode((W, H), pygame.FULLSCREEN)
clock = pygame.time.Clock()

WHITE=(255,255,255); BLACK=(20,20,20); BLUE=(50,120,255); GREEN=(0,180,100); YELLOW=(255,180,0); RED=(220,50,50); ORANGE=(255,120,0); PURPLE=(150,80,200); PINK=(255,100,180); BROWN=(150,90,40); LIGHT_BLUE=(100,200,255); GOLD=(255,215,0)
font_big = pygame.font.SysFont("Arial", int(W*0.06), bold=True)
font_small = pygame.font.SysFont("Arial", int(W*0.04), bold=True)
font_tiny = pygame.font.SysFont("Arial", int(W*0.034), bold=True)
font_cele = pygame.font.SysFont("Arial", int(W*0.11), bold=True)
font_huge = pygame.font.SysFont("Arial", int(W*0.09), bold=True)

KEEP_VISIBLE = 0.35
HINT_COST = 10
BUY_MOVES_COST = 20
COINS_PER_LEVEL = 50
AD_REWARDED_COINS = 30

SAVE_FILE = "memory_save.json"
def save_game():
    data = {"level": level_idx, "coins": coins, "score": score}
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(data, f)
    except: pass

def load_game():
    global level_idx, coins, score
    try:
        if os.path.exists(SAVE_FILE):
            with open(SAVE_FILE, "r") as f:
                data = json.load(f)
                level_idx = data.get("level", 0)
                coins = data.get("coins", 0)
                score = data.get("score", 0)
                if level_idx >= len(LEVELS): level_idx = 0
    except: pass

LEVELS = [
    {"name": "LEVEL 1", "rows": 3, "cols": 4, "max_moves": 999, "desc": "12 Cards - Easy Start", "theme": "fruits"},
    {"name": "LEVEL 2", "rows": 4, "cols": 4, "max_moves": 40, "desc": "16 Cards - Take Your Time", "theme": "fruits"},
    {"name": "LEVEL 3", "rows": 4, "cols": 4, "max_moves": 38, "desc": "Animals - Relax", "theme": "animals"},
    {"name": "LEVEL 4", "rows": 4, "cols": 5, "max_moves": 42, "desc": "20 Cards - More Cards", "theme": "animals"},
    {"name": "LEVEL 5", "rows": 4, "cols": 4, "max_moves": 32, "desc": "16 Cards - Focus!", "theme": "mix"},
    {"name": "LEVEL 6", "rows": 5, "cols": 4, "max_moves": 36, "desc": "20 Cards - Mix", "theme": "mix"},
    {"name": "LEVEL 7", "rows": 4, "cols": 4, "max_moves": 30, "desc": "16 Cards - Remember Well", "theme": "mix"},
    {"name": "LEVEL 8", "rows": 5, "cols": 4, "max_moves": 32, "desc": "20 Cards - Challenge", "theme": "mix"},
    {"name": "LEVEL 9", "rows": 4, "cols": 5, "max_moves": 30, "desc": "20 Cards - Hard", "theme": "mix"},
    {"name": "LEVEL 10", "rows": 5, "cols": 4, "max_moves": 28, "desc": "20 Cards - Final Boss", "theme": "mix"},
]

FRUITS = ["apple", "banana", "orange", "watermelon", "grapes", "mango", "strawberry", "pineapple", "kiwi", "lemon"]
ANIMALS = ["lion", "elephant", "dog", "cat", "rabbit", "bird", "fish", "tiger", "monkey", "panda"]
MIX = ["apple", "lion", "banana", "elephant", "orange", "dog", "watermelon", "cat", "mango", "tiger"]

bubbles_game = []
for i in range(25):
    bubbles_game.append({'x': random.randint(0,W), 'y': random.randint(0,H), 'r': random.randint(10,40), 'speed': random.uniform(0.5, 2.0), 'dx': random.uniform(-0.5, 0.5), 'alpha': random.randint(20,60)})
bubbles_preview = []
for i in range(30):
    bubbles_preview.append({'x': random.randint(0,W), 'y': random.randint(0,H), 'r': random.randint(20,80), 'speed': random.uniform(0.8, 2.5), 'dx': random.uniform(-1, 1)})
stars = []
for i in range(20):
    stars.append({'x': random.randint(0,W), 'y': random.randint(0,int(H*0.2)), 'r': random.randint(2,5), 'phase': random.uniform(0, 6.28)})
anim_time = 0

def draw_animated_bg(is_preview=False):
    global anim_time
    anim_time += 0.02
    if is_preview:
        base_r = int(135 + 20*math.sin(anim_time)); base_g = int(206 + 15*math.sin(anim_time+1)); base_b = 250
        screen.fill((base_r, base_g, base_b))
        for b in bubbles_preview:
            b['y'] -= b['speed']; b['x'] += b['dx']
            if b['y'] < -b['r']: b['y'] = H + b['r']; b['x'] = random.randint(0,W)
            s = pygame.Surface((b['r']*2, b['r']*2), pygame.SRCALPHA)
            pygame.draw.circle(s, (255,255,255,70), (b['r'], b['r']), b['r'])
            pygame.draw.circle(s, (255,255,255,180), (b['r'], b['r']), b['r'], 3)
            screen.blit(s, (b['x']-b['r'], b['y']-b['r']))
    else:
        r = int(25 + 15*math.sin(anim_time*0.5)); g = int(30 + 10*math.sin(anim_time*0.7)); bcol = int(80 + 20*math.sin(anim_time*0.5))
        screen.fill((r, g, bcol))
        for st in stars:
            st['phase'] += 0.08
            alpha = int(100 + 100*math.sin(st['phase']))
            if alpha < 0: alpha = 0
            if alpha > 255: alpha = 255
            s = pygame.Surface((st['r']*2, st['r']*2), pygame.SRCALPHA)
            pygame.draw.circle(s, (255,255,255,alpha), (st['r'], st['r']), st['r'])
            screen.blit(s, (st['x'], st['y']))
        for bub in bubbles_game:
            bub['y'] -= bub['speed']; bub['x'] += bub['dx']
            if bub['y'] < -bub['r']: bub['y'] = H + bub['r']; bub['x'] = random.randint(0,W)
            s = pygame.Surface((bub['r']*2, bub['r']*2), pygame.SRCALPHA)
            pygame.draw.circle(s, (255,255,255,bub['alpha']), (bub['r'], bub['r']), bub['r'])
            screen.blit(s, (bub['x']-bub['r'], bub['y']-bub['r']))
        # --- BANNER AD - Hapa ndipo Ad ya kweli itaonekana baada ya APK ---
        # Sasa tunaonyesha sehemu ya Ad ili ujue iko wapi. Baada ya APK, Google itaweka Ad za kweli hapa.
        pygame.draw.rect(screen, (255,255,255), (0, H-50, W, 50))
        pygame.draw.rect(screen, (200,200,200), (0, H-50, W, 50), 2)
        ad_t = font_tiny.render(f"AD - {BANNER_AD_UNIT_ID}", True, BLACK)
        screen.blit(ad_t, ((W-ad_t.get_width())//2, H-35))

def get_cell(rows, cols):
    cell_w = int(W*0.88/cols)
    cell_h = int(H*0.44/rows)
    return min(cell_w, cell_h)

def draw_fruit(name, cx, cy, s):
    s = int(s*1.35)
    if name == "apple":
        pygame.draw.circle(screen, RED, (cx, cy), s)
        pygame.draw.rect(screen, GREEN, (cx-3, cy-s-6, 6, 12))
    elif name == "banana":
        pygame.draw.arc(screen, YELLOW, (cx-s, cy-s, s*2, s*2), 0.5, 3.5, 16)
    elif name == "orange":
        pygame.draw.circle(screen, ORANGE, (cx, cy), s)
        pygame.draw.rect(screen, GREEN, (cx-3, cy-s-6, 6, 12))
    elif name == "watermelon":
        pygame.draw.circle(screen, GREEN, (cx, cy), s)
        pygame.draw.circle(screen, RED, (cx, cy), s-8)
    elif name == "grapes":
        for dx, dy in [(-14,-10),(14,-10),(-14,12),(14,12),(0,0)]:
            pygame.draw.circle(screen, PURPLE, (cx+dx, cy+dy), 13)
    elif name == "mango":
        pygame.draw.ellipse(screen, (255,200,0), (cx-26, cy-22, 52, 58))
    elif name == "strawberry":
        pygame.draw.circle(screen, RED, (cx, cy-5), s-3)
        pygame.draw.polygon(screen, RED, [(cx, cy+30), (cx-26, cy), (cx+26, cy)])
        pygame.draw.polygon(screen, GREEN, [(cx, cy-s), (cx-16, cy-s-12), (cx+16, cy-s-12)])
    elif name == "pineapple":
        pygame.draw.ellipse(screen, YELLOW, (cx-22, cy-12, 44, 58))
        for dx in [-12, 0, 12]:
            pygame.draw.line(screen, GREEN, (cx+dx, cy-14), (cx+dx, cy-32), 5)
    elif name == "kiwi":
        pygame.draw.circle(screen, BROWN, (cx, cy), s)
        pygame.draw.circle(screen, GREEN, (cx, cy), s-7)
    elif name == "lemon":
        pygame.draw.ellipse(screen, YELLOW, (cx-26, cy-14, 52, 28))

def draw_animal(name, cx, cy, s):
    s = int(s*1.35)
    if name == "lion":
        for dx, dy in [(-22,-22),(22,-22),(-26,0),(26,0)]:
            pygame.draw.circle(screen, ORANGE, (cx+dx, cy+dy), 12)
        pygame.draw.circle(screen, (255,220,150), (cx, cy), s)
        pygame.draw.circle(screen, BLACK, (cx-12, cy-5), 5)
        pygame.draw.circle(screen, BLACK, (cx+12, cy-5), 5)
        pygame.draw.circle(screen, BLACK, (cx, cy+8), 6)
    elif name == "elephant":
        pygame.draw.circle(screen, (150,150,180), (cx, cy), s)
        pygame.draw.rect(screen, (130,130,160), (cx-6, cy+5, 12, 30), border_radius=6)
        pygame.draw.circle(screen, BLACK, (cx-12, cy-5), 5)
        pygame.draw.circle(screen, BLACK, (cx+12, cy-5), 5)
    elif name == "dog":
        pygame.draw.circle(screen, BROWN, (cx, cy), s)
        pygame.draw.circle(screen, BLACK, (cx-12, cy-5), 5)
        pygame.draw.circle(screen, BLACK, (cx+12, cy-5), 5)
        pygame.draw.circle(screen, BLACK, (cx, cy+8), 6)
    elif name == "cat":
        pygame.draw.circle(screen, (200,200,200), (cx, cy), s)
        pygame.draw.polygon(screen, (200,200,200), [(cx-22, cy-15), (cx-14, cy-38), (cx-2, cy-18)])
        pygame.draw.polygon(screen, (200,200,200), [(cx+22, cy-15), (cx+14, cy-38), (cx+2, cy-18)])
        pygame.draw.circle(screen, GREEN, (cx-12, cy-2), 6)
        pygame.draw.circle(screen, GREEN, (cx+12, cy-2), 6)
    elif name == "rabbit":
        pygame.draw.ellipse(screen, WHITE, (cx-14, cy-38, 12, 32))
        pygame.draw.ellipse(screen, WHITE, (cx+2, cy-38, 12, 32))
        pygame.draw.circle(screen, WHITE, (cx, cy), s)
        pygame.draw.circle(screen, BLACK, (cx-12, cy-2), 5)
        pygame.draw.circle(screen, BLACK, (cx+12, cy-2), 5)
    elif name == "bird":
        pygame.draw.circle(screen, LIGHT_BLUE, (cx, cy), s)
        pygame.draw.polygon(screen, YELLOW, [(cx+18, cy), (cx+40, cy+4), (cx+18, cy+12)])
        pygame.draw.circle(screen, BLACK, (cx+10, cy-5), 5)
    elif name == "fish":
        pygame.draw.ellipse(screen, ORANGE, (cx-10, cy, 55, 40))
        pygame.draw.polygon(screen, ORANGE, [(cx+22, cy), (cx+38, cy-14), (cx+38, cy+14)])
        pygame.draw.circle(screen, BLACK, (cx-20, cy-3), 5)
    elif name == "tiger":
        pygame.draw.circle(screen, ORANGE, (cx, cy), s)
        pygame.draw.circle(screen, BLACK, (cx-12, cy-5), 5)
        pygame.draw.circle(screen, BLACK, (cx+12, cy-5), 5)
        pygame.draw.circle(screen, WHITE, (cx, cy+12), 12)
    elif name == "monkey":
        pygame.draw.circle(screen, BROWN, (cx, cy), s)
        pygame.draw.circle(screen, (255,220,180), (cx, cy+3), s-10)
        pygame.draw.circle(screen, BLACK, (cx-12, cy-5), 5)
        pygame.draw.circle(screen, BLACK, (cx+12, cy-5), 5)
    elif name == "panda":
        pygame.draw.circle(screen, WHITE, (cx, cy), s)
        pygame.draw.circle(screen, BLACK, (cx-20, cy-20), 10)
        pygame.draw.circle(screen, BLACK, (cx+20, cy-20), 10)
        pygame.draw.circle(screen, BLACK, (cx-12, cy-2), 8)
        pygame.draw.circle(screen, BLACK, (cx+12, cy-2), 8)

def draw_content(idx, theme, cx, cy, s):
    if theme == "fruits":
        draw_fruit(FRUITS[idx % len(FRUITS)], cx, cy, s)
    elif theme == "animals":
        draw_animal(ANIMALS[idx % len(ANIMALS)], cx, cy, s)
    else:
        n = MIX[idx % len(MIX)]
        if n in FRUITS: draw_fruit(n, cx, cy, s)
        else: draw_animal(n, cx, cy, s)

def make_level():
    cfg = LEVELS[level_idx]
    pairs = (cfg["rows"]*cfg["cols"])//2
    cards=[]
    for i in range(pairs): cards.append(i); cards.append(i)
    random.shuffle(cards)
    grid=[]; idx=0
    for r in range(cfg["rows"]):
        row=[]
        for c in range(cfg["cols"]):
            row.append(cards[idx]); idx+=1
        grid.append(row)
    return grid

def celebration(next_name, coins_earned):
    confetti=[{'x': random.randint(0,W), 'y': random.randint(-H,0), 'c': random.choice([RED,YELLOW,GREEN,BLUE,PINK,ORANGE]), 's': random.randint(6,12)} for _ in range(40)]
    start=time.time()
    while time.time()-start < 2.0:
        draw_animated_bg(False)
        for cf in confetti:
            cf['y']+=12
            if cf['y']>H: cf['y']=-10
            pygame.draw.rect(screen, cf['c'], (cf['x'], cf['y'], cf['s'], cf['s']//2))
        bw=int(W*0.85); bh=int(H*0.28); bx=(W-bw)//2; by=(H-bh)//2
        pygame.draw.rect(screen, WHITE, (bx,by,bw,bh), border_radius=20)
        t1=font_cele.render("CONGRATS!", True, GREEN)
        screen.blit(t1, ((W-t1.get_width())//2, by+15))
        t2=font_small.render(f"+{coins_earned} COINS!", True, GOLD)
        screen.blit(t2, ((W-t2.get_width())//2, by+int(H*0.09)))
        t3=font_tiny.render(f"Next: {next_name}", True, BLACK)
        screen.blit(t3, ((W-t3.get_width())//2, by+int(H*0.16)))
        pygame.display.update()
        clock.tick(30)

def game_over_screen():
    start=time.time()
    while time.time()-start < 4.0:
        draw_animated_bg(False)
        for i in range(30):
            random.seed(int(time.time()*1000+i))
            pygame.draw.rect(screen, random.choice([RED,YELLOW,GREEN,BLUE,PINK]), (random.randint(0,W), random.randint(0,H)), (12, 8))
        bw=int(W*0.90); bh=int(H*0.40); bx=(W-bw)//2; by=(H-bh)//2
        pygame.draw.rect(screen, WHITE, (bx,by,bw,bh), border_radius=25)
        pygame.draw.rect(screen, GOLD, (bx,by,bw,bh), 6, border_radius=25)
        t1=font_huge.render("GAME OVER!", True, GREEN)
        screen.blit(t1, ((W-t1.get_width())//2, by+15))
        t2=font_small.render("YOU FINISHED ALL 10 LEVELS!", True, BLACK)
        screen.blit(t2, ((W-t2.get_width())//2, by+int(H*0.10)))
        t3=font_small.render(f"Final Score: {score} | Coins: {coins}", True, GOLD)
        screen.blit(t3, ((W-t3.get_width())//2, by+int(H*0.16)))
        t4=font_small.render("YOU ARE A MEMORY MASTER!", True, PURPLE)
        screen.blit(t4, ((W-t4.get_width())//2, by+int(H*0.22)))
        t5=font_tiny.render("TAP TO PLAY AGAIN FROM LEVEL 1", True, BLACK)
        screen.blit(t5, ((W-t5.get_width())//2, by+int(H*0.30)))
        pygame.display.update()
        clock.tick(30)
        for event in pygame.event.get():
            if event.type==pygame.MOUSEBUTTONDOWN:
                return
            if event.type==pygame.QUIT:
                pygame.quit(); exit()

def show_rewarded_ad():
    # Hapa ndipo Ad ya kweli ya AdMob itakapoplay baada ya APK.
    # Kwa sasa kwenye Pygame, tunaonyesha Ad ya mfano kwa sekunde 5 ili mchezaji aone inavyofanya kazi.
    # AdMob ID ya kweli ni: REWARDED_AD_UNIT_ID (tayari imewekwa juu)
    global coins, msg
    start = time.time()
    ad_duration = 5.0
    ad_colors = [RED, YELLOW, GREEN, BLUE, ORANGE, PINK]
    while True:
        elapsed = time.time() - start
        remaining = int(ad_duration - elapsed) + 1
        if remaining < 0: remaining = 0
        color_idx = int(elapsed * 2) % len(ad_colors)
        screen.fill((20, 20, 30))
        ad_box_x = int(W*0.08); ad_box_y = int(H*0.20); ad_box_w = int(W*0.84); ad_box_h = int(H*0.45)
        pygame.draw.rect(screen, ad_colors[color_idx], (ad_box_x, ad_box_y, ad_box_w, ad_box_h), border_radius=20)
        pygame.draw.rect(screen, WHITE, (ad_box_x, ad_box_y, ad_box_w, ad_box_h), 4, border_radius=20)
        t_ad = font_tiny.render("ADVERTISEMENT - AdMob", True, WHITE)
        screen.blit(t_ad, (ad_box_x + 20, ad_box_y + 10))
        t1 = font_big.render("Your Ad Here", True, WHITE)
        screen.blit(t1, ((W-t1.get_width())//2, int(H*0.30)))
        t2 = font_small.render("Real ads will show after APK", True, WHITE)
        screen.blit(t2, ((W-t2.get_width())//2, int(H*0.36)))
        pygame.draw.ellipse(screen, RED, (int(W*0.40), int(H*0.42), int(W*0.20), int(H*0.12)))
        t_cola = font_tiny.render("AD", True, WHITE)
        screen.blit(t_cola, ((W-t_cola.get_width())//2, int(H*0.47)))
        if remaining > 0:
            t_count = font_big.render(f"Ad ends in {remaining}...", True, YELLOW)
            screen.blit(t_count, ((W-t_count.get_width())//2, int(H*0.68)))
        else:
            pygame.draw.rect(screen, GREEN, (int(W*0.20), int(H*0.68), int(W*0.60), int(H*0.08)), border_radius=15)
            t_claim = font_small.render("TAP TO CLAIM +30 COINS!", True, WHITE)
            screen.blit(t_claim, ((W-t_claim.get_width())//2, int(H*0.695)))
        bar_w = int(W*0.84); bar_x = int(W*0.08); bar_y = int(H*0.78)
        pygame.draw.rect(screen, (100,100,100), (bar_x, bar_y, bar_w, 15), border_radius=7)
        progress = min(1.0, elapsed / ad_duration)
        pygame.draw.rect(screen, GREEN, (bar_x, bar_y, int(bar_w * progress), 15), border_radius=7)
        pygame.display.update()
        clock.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); exit()
            if event.type == pygame.MOUSEBUTTONDOWN and remaining <= 0:
                mx, my = pygame.mouse.get_pos()
                if int(W*0.20) <= mx <= int(W*0.80) and int(H*0.68) <= my <= int(H*0.76):
                    coins += AD_REWARDED_COINS
                    msg = f"Ad Watched! +{AD_REWARDED_COINS} Coins! Thanks!"
                    save_game()
                    return
        if elapsed > ad_duration + 10:
            coins += AD_REWARDED_COINS
            msg = f"Ad Watched! +{AD_REWARDED_COINS} Coins!"
            save_game()
            return

level_idx=0; coins=0; score=0
load_game()
grid=make_level()
cfg0=LEVELS[level_idx]
open_cards=[[False]*cfg0["cols"] for _ in range(cfg0["rows"])]; found=[[False]*cfg0["cols"] for _ in range(cfg0["rows"])]
choice=[]; moves=0; msg="Tap 2 cards!"; won=False; remaining=(cfg0["rows"]*cfg0["cols"])//2; game_over=False; game_over_time=0
streak=0; hint_show=None; hint_time=0
coins_total_earned=0
previewing=True
show_shop=False
daily_claimed=False
ad_watch_count=0

CARD_BACK_CACHE={}
def get_card_back(cell):
    if cell not in CARD_BACK_CACHE:
        surf=pygame.Surface((cell, cell), pygame.SRCALPHA)
        pygame.draw.rect(surf, BLUE, (0,0,cell,cell), border_radius=20)
        pygame.draw.rect(surf, WHITE, (0,0,cell,cell), 3, border_radius=20)
        f=pygame.font.SysFont("Arial", int(cell*0.5), bold=True)
        t=f.render("?", True, WHITE)
        surf.blit(t, ((cell-t.get_width())//2, (cell-t.get_height())//2))
        CARD_BACK_CACHE[cell]=surf
    return CARD_BACK_CACHE[cell]

def draw_shop():
    draw_animated_bg(False)
    t1=font_big.render("GET FREE COINS!", True, YELLOW)
    screen.blit(t1, ((W-t1.get_width())//2, int(H*0.03)))
    t_coin=font_small.render(f"Your Coins: {coins}", True, GOLD)
    screen.blit(t_coin, ((W-t_coin.get_width())//2, int(H*0.08)))
    pygame.draw.rect(screen, GREEN, (int(W*0.05), int(H*0.15), int(W*0.9), int(H*0.10)), border_radius=15)
    tw=font_small.render("WATCH AD - GET +30 COINS FREE!", True, WHITE)
    screen.blit(tw, ((W-tw.get_width())//2, int(H*0.175)))
    tw2=font_tiny.render("Tap here, watch Ad 30 sec, get Coins!", True, WHITE)
    screen.blit(tw2, ((W-tw2.get_width())//2, int(H*0.21)))
    pygame.draw.rect(screen, GOLD, (int(W*0.05), int(H*0.28), int(W*0.9), int(H*0.10)), border_radius=15)
    td=font_small.render("DAILY REWARD - +20 COINS!" if not daily_claimed else "DAILY REWARD CLAIMED!", True, BLACK)
    screen.blit(td, ((W-td.get_width())//2, int(H*0.305)))
    td2=font_tiny.render("Come back every day for free Coins!", True, BLACK)
    screen.blit(td2, ((W-td2.get_width())//2, int(H*0.34)))
    t_info = font_tiny.render("This game is 100% FREE! Ads help us keep it free.", True, WHITE)
    screen.blit(t_info, ((W-t_info.get_width())//2, int(H*0.45)))
    t_info2 = font_tiny.render("No payment needed. Just watch Ads for Coins.", True, WHITE)
    screen.blit(t_info2, ((W-t_info2.get_width())//2, int(H*0.48)))
    pygame.draw.rect(screen, RED, (int(W*0.05), int(H*0.88), int(W*0.9), int(H*0.06)), border_radius=12)
    tb=font_small.render("BACK TO GAME", True, WHITE)
    screen.blit(tb, ((W-tb.get_width())//2, int(H*0.895)))
    pygame.display.update()

def watch_ad():
    global coins, ad_watch_count, msg
    show_rewarded_ad()
    ad_watch_count+=1

def draw_all():
    cfg=LEVELS[level_idx]
    ROWS=cfg["rows"]; COLS=cfg["cols"]
    CELL=get_cell(ROWS, COLS); GAP=int(W*0.015)
    SX=(W-(COLS*CELL+(COLS-1)*GAP))//2; SY=int(H*0.27)
    if previewing:
        draw_animated_bg(True)
        t1=font_big.render(cfg["name"], True, WHITE)
        sh=font_big.render(cfg["name"], True, BLACK)
        screen.blit(sh, ((W-t1.get_width())//2+3, int(H*0.02)+3))
        screen.blit(t1, ((W-t1.get_width())//2, int(H*0.02)))
        t2=font_tiny.render("LOOK AND MEMORIZE!", True, WHITE)
        screen.blit(t2, ((W-t2.get_width())//2, int(H*0.07)))
        t_coin=font_small.render(f"Coins: {coins}", True, GOLD)
        screen.blit(t_coin, (int(W*0.05), int(H*0.02)))
        positions=[]
        for r in range(ROWS):
            row=[]
            for c in range(COLS):
                x=SX+c*(CELL+GAP); y=SY+r*(CELL+GAP)
                row.append((x,y))
                idx=grid[r][c]; cx=x+CELL//2; cy=y+CELL//2; s=int(CELL*0.30)
                pygame.draw.rect(screen, WHITE, (x,y,CELL,CELL), border_radius=18)
                pygame.draw.rect(screen, YELLOW, (x,y,CELL,CELL), 4, border_radius=18)
                draw_content(idx, cfg["theme"], cx, cy, s)
            positions.append(row)
        box_y=int(H*0.84)
        pygame.draw.rect(screen, GREEN, (int(W*0.05), box_y, int(W*0.9), int(H*0.07)), border_radius=15)
        tm2=font_small.render("TAP ANYWHERE TO START PLAYING", True, WHITE)
        screen.blit(tm2, ((W-tm2.get_width())//2, box_y+int(H*0.02)))
        pygame.display.update()
        return positions, CELL, int(W*0.05), int(H*0.16), int(W*0.36), int(H*0.16), -100, -100
    draw_animated_bg(False)
    t1=font_big.render(cfg["name"], True, YELLOW)
    screen.blit(t1, ((W-t1.get_width())//2, int(H*0.015)))
    t_coin=font_small.render(f"Coins: {coins}", True, GOLD)
    screen.blit(t_coin, (int(W*0.05), int(H*0.015)))
    bx=int(W*0.88); by=int(H*0.02)
    pygame.draw.circle(screen, RED, (bx,by), int(W*0.05))
    tr=font_small.render("R", True, WHITE)
    screen.blit(tr, (bx-tr.get_width()//2, by-tr.get_height()//2))
    t2=font_tiny.render(cfg["desc"], True, WHITE)
    screen.blit(t2, ((W-t2.get_width())//2, int(H*0.06)))
    if cfg["max_moves"]<999:
        txt=f"Score: {score} | Left: {cfg['max_moves']-moves} | Pairs: {remaining}"
    else:
        txt=f"Score: {score} | Moves: {moves} | Pairs: {remaining}"
    t3=font_small.render(txt, True, WHITE)
    screen.blit(t3, ((W-t3.get_width())//2, int(H*0.095)))
    for i in range(len(LEVELS)):
        dx=int(W*0.15)+i*int(W*0.075)
        col=GREEN if i<level_idx else (YELLOW if i==level_idx else (100,100,100))
        pygame.draw.circle(screen, col, (dx, int(H*0.135)), 8)
    btn_y=int(H*0.16)
    shop_x=int(W*0.05); shop_w=int(W*0.22)
    pygame.draw.rect(screen, GOLD, (shop_x, btn_y, shop_w, int(H*0.035)), border_radius=10)
    ts=font_tiny.render("FREE COINS", True, BLACK)
    screen.blit(ts, (shop_x+(shop_w-ts.get_width())//2, btn_y+6))
    hint_x=int(W*0.30); hint_w=int(W*0.32)
    can_hint = coins >= HINT_COST
    pygame.draw.rect(screen, GREEN if can_hint else (100,100,100), (hint_x, btn_y, hint_w, int(H*0.035)), border_radius=10)
    th=font_tiny.render(f"HINT -10 Coins", True, WHITE)
    screen.blit(th, (hint_x+(hint_w-th.get_width())//2, btn_y+6))
    buy_x=int(W*0.65); buy_w=int(W*0.30)
    if cfg["max_moves"]<999:
        pygame.draw.rect(screen, GOLD if coins>=BUY_MOVES_COST else (100,100,100), (buy_x, btn_y, buy_w, int(H*0.035)), border_radius=10)
        tb=font_tiny.render(f"+5 MOVES -20", True, BLACK)
        screen.blit(tb, (buy_x+(buy_w-tb.get_width())//2, btn_y+6))
    else:
        pygame.draw.rect(screen, ORANGE, (buy_x, btn_y, buy_w, int(H*0.035)), border_radius=10)
        tb=font_tiny.render(f"Streak: {streak}/3", True, WHITE)
        screen.blit(tb, (buy_x+(buy_w-tb.get_width())//2, btn_y+6))
    positions=[]
    back_img=get_card_back(CELL)
    for r in range(ROWS):
        row=[]
        for c in range(COLS):
            x=SX+c*(CELL+GAP); y=SY+r*(CELL+GAP)
            row.append((x,y))
            idx=grid[r][c]; cx=x+CELL//2; cy=y+CELL//2; s=int(CELL*0.32)
            is_hint = hint_show and (r,c) in hint_show
            if found[r][c] or is_hint:
                pygame.draw.rect(screen, YELLOW if is_hint and not found[r][c] else (200,255,200), (x,y,CELL,CELL), border_radius=18)
                draw_content(idx, cfg["theme"], cx, cy, s)
            elif open_cards[r][c]:
                pygame.draw.rect(screen, WHITE, (x,y,CELL,CELL), border_radius=20)
                draw_content(idx, cfg["theme"], cx, cy, s)
            else:
                screen.blit(back_img, (x,y))
        positions.append(row)
    box_y=int(H*0.84)
    if game_over:
        pygame.draw.rect(screen, RED, (int(W*0.05), box_y, int(W*0.9), int(H*0.09)), border_radius=15)
        t1=font_small.render("OUT OF MOVES! TAP HERE TO RETRY", True, WHITE)
        screen.blit(t1, ((W-t1.get_width())//2, box_y+8))
        t3=font_tiny.render(f"Watch Ad for FREE Coins!", True, YELLOW)
        screen.blit(t3, ((W-t3.get_width())//2, box_y+int(H*0.05)))
    else:
        pygame.draw.rect(screen, WHITE, (int(W*0.05), box_y, int(W*0.9), int(H*0.05)), border_radius=15)
        tm=font_tiny.render(msg, True, BLACK)
        screen.blit(tm, ((W-tm.get_width())//2, box_y+int(H*0.012)))
    pygame.display.update()
    return positions, CELL, hint_x, btn_y, buy_x, btn_y, shop_x, btn_y

def start_preview():
    global previewing
    previewing=True

def retry():
    global grid, open_cards, found, choice, moves, remaining, won, game_over, msg, game_over_time, streak, hint_show
    cfg=LEVELS[level_idx]
    grid=make_level(); open_cards=[[False]*cfg["cols"] for _ in range(cfg["rows"])]; found=[[False]*cfg["cols"] for _ in range(cfg["rows"])]
    choice=[]; moves=0; remaining=(cfg["rows"]*cfg["cols"])//2; won=False; game_over=False; msg=f"Retry {cfg['name']}!"; game_over_time=0; streak=0; hint_show=None
    start_preview()

def buy_moves():
    global coins, moves, game_over, msg, game_over_time
    cfg=LEVELS[level_idx]
    if cfg["max_moves"]>=999:
        msg="This level has no limit!"; return
    if coins < BUY_MOVES_COST:
        msg=f"Not enough coins! Watch Ad for +30 Coins FREE!"
        return
    coins-=BUY_MOVES_COST
    moves=max(0, moves-5)
    game_over=False
    game_over_time=0
    msg="+5 MOVES! Keep playing!"
    save_game()

def use_hint():
    global hint_show, hint_time, msg, coins
    if coins < HINT_COST:
        msg=f"Not enough coins! Need {HINT_COST}, you have {coins}. Watch Ad FREE!"
        return
    cfg=LEVELS[level_idx]
    for r in range(cfg["rows"]):
        for c in range(cfg["cols"]):
            if not found[r][c] and not open_cards[r][c]:
                val=grid[r][c]
                for r2 in range(cfg["rows"]):
                    for c2 in range(cfg["cols"]):
                        if (r2,c2)!=(r,c) and grid[r2][c2]==val and not found[r2][c2]:
                            coins-=HINT_COST
                            hint_show=[(r,c),(r2,c2)]
                            hint_time=time.time()
                            msg=f"HINT! -10 Coins! You have {coins} left"
                            save_game()
                            return

def check():
    global score, moves, msg, won, remaining, game_over, level_idx, grid, open_cards, found, choice, game_over_time, streak, coins, coins_total_earned
    if len(choice)!=2: return
    cfg=LEVELS[level_idx]
    r1,c1=choice[0]; r2,c2=choice[1]
    draw_all()
    time.sleep(KEEP_VISIBLE)
    moves+=1
    if grid[r1][c1]==grid[r2][c2]:
        found[r1][c1]=True; found[r2][c2]=True; score+=100; remaining-=1; streak+=1; msg="CORRECT! +100"; choice=[]
        if streak>=3 and cfg["max_moves"]<999:
            moves=max(0, moves-5)
            streak=0
            msg="STREAK! +5 MOVES BONUS!"
        save_game()
        if remaining==0:
            won=True; score+=200; coins+=COINS_PER_LEVEL; coins_total_earned+=COINS_PER_LEVEL
            save_game()
            if level_idx < len(LEVELS)-1:
                celebration(LEVELS[level_idx+1]["name"], COINS_PER_LEVEL); level_idx+=1
            else:
                celebration("YOU FINISHED ALL 10!", COINS_PER_LEVEL)
                game_over_screen()
                level_idx=0; score=0
                save_game()
            cfg2=LEVELS[level_idx]
            grid=make_level(); open_cards=[[False]*cfg2["cols"] for _ in range(cfg2["rows"])]; found=[[False]*cfg2["cols"] for _ in range(cfg2["rows"])]; moves=0; remaining=(cfg2["rows"]*cfg2["cols"])//2; won=False; game_over=False; streak=0; msg=f"Welcome to {LEVELS[level_idx]['name']}! +50 Coins!" if level_idx!=0 else "NEW GAME! Start from LEVEL 1!"
            start_preview()
    else:
        streak=0
        msg="WRONG! Try again"
        open_cards[r1][c1]=False; open_cards[r2][c2]=False; choice=[]
        if moves >= cfg["max_moves"] and cfg["max_moves"]<999:
            game_over=True; game_over_time=time.time()

running=True
positions=None; CELL_NOW=0; hint_x=0; hint_y=0; buy_x=0; buy_y=0; shop_x=0; shop_y=0
while running:
    if show_shop:
        draw_shop()
        for event in pygame.event.get():
            if event.type==pygame.QUIT: running=False; save_game()
            if event.type==pygame.MOUSEBUTTONDOWN:
                mx,my=pygame.mouse.get_pos()
                if int(W*0.05)<=mx<=int(W*0.95) and int(H*0.15)<=my<=int(H*0.25):
                    watch_ad()
                if int(W*0.05)<=mx<=int(W*0.95) and int(H*0.28)<=my<=int(H*0.38):
                    if not daily_claimed:
                        coins+=20; daily_claimed=True
                        msg="Daily Reward +20 Coins!"
                        save_game()
                    else:
                        msg="Already claimed today!"
                if int(W*0.05)<=mx<=int(W*0.95) and int(H*0.88)<=my<=int(H*0.94):
                    show_shop=False
        clock.tick(30)
        continue
    if previewing:
        positions, CELL_NOW, hint_x, hint_y, buy_x, buy_y, shop_x, shop_y = draw_all()
        for event in pygame.event.get():
            if event.type==pygame.QUIT: running=False
            if event.type==pygame.MOUSEBUTTONDOWN:
                previewing=False
                msg="Now Play! Find matching!"
        clock.tick(30)
        continue
    if hint_show and time.time()-hint_time>1.0:
        hint_show=None
    positions, CELL_NOW, hint_x, hint_y, buy_x, buy_y, shop_x, shop_y = draw_all()
    for event in pygame.event.get():
        if event.type==pygame.QUIT: running=False; save_game()
        if event.type==pygame.MOUSEBUTTONDOWN:
            mx,my=pygame.mouse.get_pos()
            bx=int(W*0.88); by=int(H*0.02)
            if math.sqrt((mx-bx)**2+(my-by)**2) <= int(W*0.05):
                retry(); continue
            box_y=int(H*0.84)
            if game_over and int(W*0.05)<=mx<=int(W*0.95) and box_y<=my<=box_y+int(H*0.09):
                retry(); continue
            if shop_x<=mx<=shop_x+int(W*0.22) and hint_y<=my<=hint_y+int(H*0.035):
                show_shop=True; continue
            if hint_x<=mx<=hint_x+int(W*0.32) and hint_y<=my<=hint_y+int(H*0.035):
                use_hint(); continue
            if buy_x<=mx<=buy_x+int(W*0.30) and buy_y<=my<=buy_y+int(H*0.035):
                buy_moves(); continue
            if len(choice)<2 and not won and not game_over and positions:
                cfg=LEVELS[level_idx]
                for r in range(cfg["rows"]):
                    for c in range(cfg["cols"]):
                        x,y=positions[r][c]
                        if x<=mx<=x+CELL_NOW and y<=my<=y+CELL_NOW:
                            if not open_cards[r][c] and not found[r][c]:
                                open_cards[r][c]=True; choice.append((r,c))
                                if len(choice)==2:
                                    check()
    clock.tick(30)
save_game()
pygame.quit()