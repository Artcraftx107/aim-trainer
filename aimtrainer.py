import pygame, random, time, os

pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("LowCost Aim Trainer by Artcraftx107")
font = pygame.font.SysFont(None, 50)
clock = pygame.time.Clock()

# Menu
difficulty = None
while difficulty is None:
    screen.fill((0,0,0))
    screen.blit(font.render("LowCost Aim Trainer", True, (255,255,255)), (200,100))
    screen.blit(font.render("1) Easy   2) Normal", True, (200,200,200)), (200,200))
    screen.blit(font.render("3) Hard  4) Nah you're cooked", True, (200,200,200)), (200,300))
    screen.blit(font.render("Choose difficulty using 1-4", True, (255,255,0)), (180,400))
    pygame.display.flip()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                difficulty = "Facil"
                speed = 2
            elif event.key == pygame.K_2:
                difficulty = "Normal"
                speed = 4
            elif event.key == pygame.K_3:
                difficulty = "Dificil"
                speed = 6
            elif event.key == pygame.K_4:
                difficulty = "XD"
                speed = 12

# Inicio 
target_radius = 20
score = 0
running = True
target_pos = [random.randint(50,750), random.randint(50,550)]
vx = speed * random.choice([-1,1])
vy = speed * random.choice([-1,1])
game_duration = 30
start_time = time.time()

# Record
highscore_file = "highscore.txt"
if os.path.exists(highscore_file):
    with open(highscore_file, "r") as f:
        try:
            highscore = int(f.read())
        except:
            highscore = 0
else:
    highscore = 0

# Runnear la app
while running:
    screen.fill((0,0,0))
    elapsed_time = time.time() - start_time
    remaining_time = max(0, int(game_duration - elapsed_time))

    # Mover objetivo
    target_pos[0] += vx
    target_pos[1] += vy

    # Rebote en bordes
    if target_pos[0] <= target_radius or target_pos[0] >= 800 - target_radius:
        vx *= -1
    if target_pos[1] <= target_radius or target_pos[1] >= 600 - target_radius:
        vy *= -1

    # Dibujar objetivo
    pygame.draw.circle(screen, (255,0,0), target_pos, target_radius)

    # Dibujar texto
    score_text = font.render(f"Score: {score}", True, (255,255,255))
    timer_text = font.render(f"Time: {remaining_time}", True, (255,255,255))
    highscore_text = font.render(f"Highscore: {highscore}", True, (255,255,0))
    screen.blit(score_text, (10,10))
    screen.blit(timer_text, (10,50))
    screen.blit(highscore_text, (10,90))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            if ((mouse_pos[0]-target_pos[0])**2 + (mouse_pos[1]-target_pos[1])**2) < target_radius**2:
                score += 1
                # Aumentar velocidad progresiva
                vx *= 1.05
                vy *= 1.05
                target_pos = [random.randint(50,750), random.randint(50,550)]

    pygame.display.flip()
    clock.tick(60)

    if remaining_time <= 0:
        running = False

# Game over
if score > highscore:
    highscore = score
    with open(highscore_file, "w") as f:
        f.write(str(highscore))

screen.fill((0,0,0))
end_text = font.render(f"Game Over! Your Score: {score}", True, (255,255,255))
highscore_text = font.render(f"Highscore: {highscore}", True, (255,255,0))
screen.blit(end_text, (200,250))
screen.blit(highscore_text, (200,300))
pygame.display.flip()
pygame.time.delay(5000)
pygame.quit()