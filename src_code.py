import pygame
import random

# global constants
laser_speed = 15
enemy1_health = 5
enemy2_health = 5
enemy3_health = 5
plr_health = 15
score = 0
plr_laser_lis = []
enemy_laser_lis = []
state = 'main menu'


# defining functions
def coll(rect1, rect_lis):
    """
    will check if a rect collides with
    any of the rectangles from a rect_lis
    """
    for rect2 in rect_lis:
        if rect1.colliderect(rect2):
            return True
    else:
        return False


def enemy_moment(bottom):
    """
    creating a dict, that will take the
    y coordinate of enemy, and return the
    change required in it, for a smooth
    entry animation
    """
    decre = 0
    decre_lis = []
    while len(decre_lis) < 101:
        decre_lis.append(decre)
        decre += 1
    decre_lis.reverse()

    y = -4850
    y_lis = [-4850]
    for i in decre_lis:
        y_lis.append(y + i)
        y += i

    animation_dict = dict(zip(y_lis, decre_lis))
    # this is the required dict

    return bottom + animation_dict[bottom]


def plr_laser(laser_rect_lis):
    """
    when triggered, launches a player laser and
    removes out of screen and collided lasers
    """
    for laser_rect in laser_rect_lis:
        if coll(laser_rect, enemy_laser_lis +
                [enemy2_rect, enemy2_rect, enemy3_rect]):
            laser_rect_lis.remove(laser_rect)
        else:
            display.blit(plr_laser_surf, laser_rect)
            laser_rect.y -= laser_speed

    if len(laser_rect_lis) != 0:
        return [rect for rect in laser_rect_lis if 0 < rect.bottom]
    else:
        return []


def enemy_laser(laser_rect_lis):
    """
    when triggered, launches an enemy laser and
    removes out of screen and collided lasers
    """
    for laser_rect in laser_rect_lis:
        if coll(laser_rect, plr_laser_lis + [plr_rect]):
            laser_rect_lis.remove(laser_rect)
        else:
            display.blit(enemy_laser_surf, laser_rect)
            laser_rect.y += laser_speed

    if len(laser_rect_lis) != 0:
        return [rect for rect in laser_rect_lis if 800 > rect.top]
    else:
        return []


def new_enemy():
    """
    makes a random new enemy surface
    """
    return eval(f"pygame.image.load(\"assets/enemy/"
                f"{random.randint(1, 15)}.png\").convert_alpha()")


def border(rect, width, radius):
    """
    draws border around a rect, giving good spacing
    """
    pygame.draw.rect(display, "White",
                     pygame.Rect(rect.left - 4, rect.top - 4,
                                 rect.width + 8, rect.height + 8),
                     width=width, border_radius=radius)


def font(thickness, size):
    """
    returns required type and size of font
    """
    return eval(f"pygame.font.Font(\"assets/font/"
                f"{thickness}.ttf\", {size})")


def sound(name):
    """
    returns a random or specific sound object
    """
    return eval(f"pygame.mixer.Sound"
                f"(\"assets/audio/{name}.wav\")")


pygame.init()

pygame.mouse.set_visible(False)
# removing cursor to be replaced with new cursor image later

# importing assets and creating objects
# display
display = pygame.display.set_mode((500, 800))
pygame.display.set_caption('SPACE SHOOTER')
pygame.display.set_icon(pygame.image.load("assets/icon/icon.png"))

# cursor
cursor_surf = pygame.image.load("assets/cursor/cursor.png")
cursor_rect = cursor_surf.get_rect(topleft=(pygame.mouse.get_pos()))

# game clock
clock = pygame.time.Clock()

# background
background_surf = pygame.image.load("assets/background/background.png")\
    .convert_alpha()
background_rect = background_surf.get_rect(center=(250, 400))

# player
plr_surf = pygame.image.load("assets/player/player.png").convert_alpha()
plr_rect = plr_surf.get_rect(center=(250, 680))

# enemies
enemy1_surf = new_enemy()
enemy1_rect = enemy1_surf.get_rect(midbottom=(125, -4850))

enemy2_surf = new_enemy()
enemy2_rect = enemy2_surf.get_rect(midbottom=(250, -4850))

enemy3_surf = new_enemy()
enemy3_rect = enemy3_surf.get_rect(midbottom=(375, -4850))

# lasers
plr_laser_surf = pygame.image.load("assets/lasers/player_laser.png")\
    .convert_alpha()
enemy_laser_surf = pygame.image.load("assets/lasers/enemy_laser.png")\
    .convert_alpha()

# timer for enemy lasers
enemy1_laser_timer = pygame.USEREVENT + 1
pygame.time.set_timer(enemy1_laser_timer, 550)

enemy2_laser_timer = pygame.USEREVENT + 2
pygame.time.set_timer(enemy2_laser_timer, 420)

enemy3_laser_timer = pygame.USEREVENT + 3
pygame.time.set_timer(enemy3_laser_timer, 620)


# screen elements while playing
# score
score_surf = font('thin', 25).render("Score : 0", True, "White")
score_rect = score_surf.get_rect(topright=(480, 20))

# health
health_surf = font('thin', 25).render("Health : 0", True, "White")
health_rect = health_surf.get_rect(bottomleft=(20, 780))

# pause button
pause_surf = font('thin', 35).render(" ||", True, "White")
pause_rect = pause_surf.get_rect(topleft=(20, 20))
pause_width = 2
pause_hover_sound = True


# pause screen elements
# paused text
paused_text_surf = font('thicc', 60).render("PAUSED", True, "White")
paused_text_rect = paused_text_surf.get_rect(center=(250, 280))

# resume button
resume_surf = font('thin', 25).render(" Resume", True, "White")
resume_rect = resume_surf.get_rect(center=(250, 500))
resume_width = 2
resume_hover_sound = True

# main menu button
mm_surf = font('thin', 25).render(" Main Menu", True, "White")
mm_rect = mm_surf.get_rect(center=(250, 550))
mm_width = 2
mm_hover_sound = True


# home screen elements
# game name text
space_text = font('thicc', 80).render(" SPACE", True, "White")
shooter_text = font('thicc', 80).render(" SHOOTER", True, "White")

space_text_rect = space_text.get_rect(center=(250, 200))
shooter_text_rect = shooter_text.get_rect(center=(250, 300))

# play button
play_surf = font('thin', 35).render(" PLAY", True, "White")
play_rect = play_surf.get_rect(center=(250, 500))
play_width = 2
play_hover_sound = True

# quit button
quit_surf = font('thin', 35).render(" Quit", True, "White")
quit_rect = quit_surf.get_rect(center=(250, 600))
quit_width = 2
quit_hover_sound = True


# game over screen elements
# game over text
go_surf = font('thicc', 60).render(" GAME OVER", True, "Red")
go_rect = go_surf.get_rect(center=(250, 250))

# retry button
retry_surf = font('thin', 25).render(" Retry", True, "White")
retry_rect = retry_surf.get_rect(center=(250, 450))
retry_width = 2
retry_hover_sound = True


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        # while playing the game
        if state == 'playing':
            # shooting plr_laser if left mouse button is pressed
            if event.type == pygame.MOUSEBUTTONDOWN:
                if pygame.mouse.get_pressed()[0] \
                        and not pause_rect.collidepoint(\
                        pygame.mouse.get_pos()):
                    sound('plr_laser').play()
                    plr_laser_lis.append(plr_laser_surf.get_rect\
                                             (center=plr_rect.center))

            if pause_rect.collidepoint(pygame.mouse.get_pos()):
                pause_width = 4
                # increasing border width upon mouse hover

                if pause_hover_sound:
                    # checking if sound can be played
                    sound('button_hover').play()
                    pause_hover_sound = False
                    # not allowing for sound to be played again repeatedly

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.mouse.get_pressed()[0]:
                        # pausing game if pause button is pressed
                        sound('button_pressed').play()
                        state = 'paused'

            else:
                pause_width = 2
                # decrease border width when mouse leaves hover
                pause_hover_sound = True
                # allowing sound to be played again upon hover

            if event.type == enemy1_laser_timer:
                # making sure enemy1 entry animation is done
                # and randomly deciding to shoot enemy1_laser
                if random.randint(0, 1) \
                        and enemy1_rect.bottom == 200:
                    sound('enemy_laser').play()
                    enemy_laser_lis.append(enemy_laser_surf.get_rect\
                                               (center=enemy1_rect.center))

            if event.type == enemy2_laser_timer:
                # making sure enemy2 entry animation is done
                # and randomly deciding to shoot enemy2_laser
                if random.randint(0, 1) and enemy2_rect.bottom == 200:
                    sound('enemy_laser').play()
                    enemy_laser_lis.append(enemy_laser_surf.get_rect\
                                               (center=enemy2_rect.center))

            if event.type == enemy3_laser_timer:
                # making sure enemy3 entry animation is done
                # and randomly deciding to shoot enemy3_laser
                if random.randint(0, 1) and enemy3_rect.bottom == 200:
                    sound('enemy_laser').play()
                    enemy_laser_lis.append(enemy_laser_surf.get_rect\
                                               (center=enemy3_rect.center))

        # while the game is being paused
        elif state == 'paused':
            if resume_rect.collidepoint(pygame.mouse.get_pos()):
                resume_width = 4
                # increasing border width upon mouse hover

                if resume_hover_sound:
                    # checking if sound can be played
                    sound('button_hover').play()
                    resume_hover_sound = False
                    # not allowing for sound to be played again repeatedly

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.mouse.get_pressed()[0]:
                        # resuming game if resume button is pressed
                        sound('button_pressed').play()
                        state = 'playing'

            else:
                resume_width = 2
                # decreasing border width when mouse leaves hover
                resume_hover_sound = True
                # allowing sound to be played again upon hover

            if mm_rect.collidepoint(pygame.mouse.get_pos()):
                mm_width = 4
                # increasing border width upon mouse hover

                if mm_hover_sound:
                    # checking if sound can be played
                    sound('button_hover').play()
                    mm_hover_sound = False
                    # not allowing for sound to be played again repeatedly

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.mouse.get_pressed()[0]:
                        # switching to main menu if button is pressed
                        sound('button_pressed').play()
                        state = 'main menu'

            else:
                mm_width = 2
                # decreasing border width when mouse leaves hover
                mm_hover_sound = True
                # allowing sound to be played again upon hover

        # while in main menu
        elif state == 'main menu':
            if play_rect.collidepoint(pygame.mouse.get_pos()):
                play_width = 4
                # increasing border width upon mouse hover

                if play_hover_sound:
                    # checking if sound can be played
                    sound('button_hover').play()
                    play_hover_sound = False
                    # not allowing for sound to be played again repeatedly

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.mouse.get_pressed()[0]:
                        sound('button_pressed').play()

                        # when play button is pressed, re-initiate all
                        # constants and change game state to playing
                        plr_laser_lis = []
                        enemy_laser_lis = []

                        enemy1_health = 5
                        enemy2_health = 5
                        enemy3_health = 5
                        plr_health = 15

                        score = 0
                        score_surf = font('thin', 25).render\
                            ("Score : 0", True, "White")
                        score_rect = score_surf.get_rect\
                            (topright=(480, 20))

                        enemy1_surf = new_enemy()
                        enemy1_rect = enemy1_surf.get_rect\
                            (midbottom=(125, -4850))

                        enemy2_surf = new_enemy()
                        enemy2_rect = enemy2_surf.get_rect\
                            (midbottom=(250, -4850))

                        enemy3_surf = new_enemy()
                        enemy3_rect = enemy3_surf.get_rect\
                            (midbottom=(375, -4850))

                        state = 'playing'
            else:
                play_width = 2
                # decreasing border width when mouse leaves hover
                play_hover_sound = True
                # allowing sound to be played again upon hover

            if quit_rect.collidepoint(pygame.mouse.get_pos()):
                quit_width = 4
                # increasing border width upon mouse hover

                if quit_hover_sound:
                    # checking if sound can be played
                    sound('button_hover').play()
                    quit_hover_sound = False
                    # not allowing for sound to be played again repeatedly

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.mouse.get_pressed()[0]:
                        sound('button_pressed').play()
                        # terminating the program if quit button is pressed
                        pygame.quit()
                        quit()
            else:
                quit_width = 2
                # decreasing border width when mouse leaves hover
                quit_hover_sound = True
                # allowing sound to be played again upon hover

        # when player loses
        elif state == 'game over':
            if mm_rect.collidepoint(pygame.mouse.get_pos()):
                mm_width = 4
                # increasing border width upon mouse hover

                if mm_hover_sound:
                    # checking if sound can be played
                    sound('button_hover').play()
                    mm_hover_sound = False
                    # not allowing for sound to be played again repeatedly

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.mouse.get_pressed()[0]:
                        # going to main menu if main_menu button is pressed
                        sound('button_pressed').play()
                        state = 'main menu'

            else:
                mm_width = 2
                # decreasing border width when mouse leaves hover
                mm_hover_sound = True
                # allowing sound to be played again upon hover

            if retry_rect.collidepoint(pygame.mouse.get_pos()):
                retry_width = 4
                # increasing border width upon mouse hover

                if retry_hover_sound:
                    # checking if sound can be played
                    sound('button_hover').play()
                    retry_hover_sound = False
                    # not allowing for sound to be played again repeatedly

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if pygame.mouse.get_pressed()[0]:
                        sound('button_pressed').play()
                        # re-initiating all global variables
                        # and changing game state to playing
                        plr_laser_lis = []
                        enemy_laser_lis = []

                        enemy1_health = 5
                        enemy2_health = 5
                        enemy3_health = 5
                        plr_health = 15

                        score = 0
                        score_surf = font('thin', 25).render\
                            ("Score : 0", True, "White")
                        score_rect = score_surf.get_rect\
                            (topright=(480, 20))

                        enemy1_surf = new_enemy()
                        enemy1_rect = enemy1_surf.get_rect\
                            (midbottom=(125, -4850))

                        enemy2_surf = new_enemy()
                        enemy2_rect = enemy2_surf.get_rect\
                            (midbottom=(250, -4850))

                        enemy3_surf = new_enemy()
                        enemy3_rect = enemy3_surf.get_rect\
                            (midbottom=(375, -4850))

                        state = 'playing'

            else:
                retry_width = 2
                # decreasing border width when mouse leaves hover
                retry_hover_sound = True
                # allowing sound to be played again upon hover

    # blit background
    display.blit(background_surf, background_rect)

    if state == 'playing':
        # plr moment
        plr_rect.centerx = pygame.mouse.get_pos()[0]

        # pause button
        border(pause_rect, pause_width, 10)
        display.blit(pause_surf, pause_rect)

        # updating score
        score_surf = font('thin', 25).render\
            (f"Score : {score}", True, "White")
        display.blit(score_surf, score_rect)

        # updating health
        health_surf = font('thin', 25).render\
            (f"Health : {plr_health}", True, "White")
        display.blit(health_surf, health_rect)

        # function calls
        plr_laser_lis = plr_laser(plr_laser_lis)
        enemy_laser_lis = enemy_laser(enemy_laser_lis)

        enemy1_rect.bottom = enemy_moment(enemy1_rect.bottom)
        enemy2_rect.bottom = enemy_moment(enemy2_rect.bottom)
        enemy3_rect.bottom = enemy_moment(enemy3_rect.bottom)

        # blit enemy1 if alive
        if enemy1_health:
            if not coll(enemy1_rect, plr_laser_lis):
                # checking collisions with lasers
                display.blit(enemy1_surf, enemy1_rect)
            else:
                enemy1_health -= 1
                sound('hit').play()
                # decreasing health if laser collides
        else:  # if not alive
            # re-initiating enemy, if health goes to zero
            enemy1_health = 5
            score += 1  # increasing score for killing enemy
            enemy1_surf = new_enemy()  # new random enemy surface
            # relocating and resizing enemy rect, for animation
            enemy1_rect = enemy1_surf.get_rect(midbottom=(125, -4850))

        # blit enemy2 if alive
        if enemy2_health:
            if not coll(enemy2_rect, plr_laser_lis):
                # checking collisions with lasers
                display.blit(enemy2_surf, enemy2_rect)
            else:
                sound('hit').play()
                enemy2_health -= 1
                # decreasing health if laser collides
        else:
            # re-initiating enemy, if health goes to zero
            enemy2_health = 5
            score += 1  # increasing score for killing enemy
            enemy2_surf = new_enemy()  # new random enemy surface
            # relocating and resizing enemy rect, for animation
            enemy2_rect = enemy2_surf.get_rect(midbottom=(250, -4850))

        # blit enemy3 if alive
        if enemy3_health:
            if not coll(enemy3_rect, plr_laser_lis):
                # checking collisions with lasers
                display.blit(enemy3_surf, enemy3_rect)
            else:
                sound('hit').play()
                enemy3_health -= 1
                # decreasing health if laser collides
        else:
            # re-initiating enemy, if health goes to zero
            enemy3_health = 5
            score += 1  # increasing score for killing enemy
            enemy3_surf = new_enemy()  # new random enemy surface
            # relocating and resizing enemy rect, for animation
            enemy3_rect = enemy3_surf.get_rect(midbottom=(375, -4850))

        # blit player if alive
        if plr_health:
            if not coll(plr_rect, enemy_laser_lis):
                # checking collisions with lasers
                display.blit(plr_surf, plr_rect)
            else:
                sound('hit').play()
                plr_health -= 1
                # decreasing health if laser collides
        else:
            # changing game state to 'game_over' when
            sound('lost').play()
            state = 'game over'

    elif state == 'paused':
        # making borders for buttons
        border(resume_rect, resume_width, 10)
        border(mm_rect, mm_width, 10)

        # placing text and buttons
        display.blit(paused_text_surf, paused_text_rect)
        display.blit(resume_surf, resume_rect)
        display.blit(mm_surf, mm_rect)

    elif state == 'main menu':
        # making borders for buttons
        border(play_rect, play_width, 10)
        border(quit_rect, quit_width, 10)

        # placing game name and buttons
        display.blit(play_surf, play_rect)
        display.blit(quit_surf, quit_rect)
        display.blit(space_text, space_text_rect)
        display.blit(shooter_text, shooter_text_rect)

    elif state == 'game over':
        # making borders for buttons
        border(retry_rect, retry_width, 10)
        border(mm_rect, mm_width, 10)

        # displaying achieved score
        score_surf = font('thin', 40).render\
            (f"Your Score : {score}", True, "White")
        score_rect = score_surf.get_rect(center=(250, 350))
        display.blit(score_surf, score_rect)

        # displaying game over text and placing buttons
        display.blit(go_surf, go_rect)
        display.blit(retry_surf, retry_rect)
        display.blit(mm_surf, mm_rect)

    # updating cursor
    cursor_rect.topleft = pygame.mouse.get_pos()
    display.blit(cursor_surf, cursor_rect)

    pygame.display.update()
    clock.tick(60)
