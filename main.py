import pygame
import random
import functions
from mlforkidsimages import MLforKidsImageProject

# treat this key like a password and keep it secret!
key = "042b6370-4a1f-11f1-9528-ed9639f1eae7674a5e30-8e02-4a49-b272-e87a007e1ba4"

# this will train your model and might take a little while
myproject = MLforKidsImageProject(key)
myproject.train_model()

# CHANGE THIS to the image file you want to recognize
demo = myproject.prediction("my-test-image.jpg")

label = demo["class_name"]
confidence = demo["confidence"]

# CHANGE THIS to do something different with the result
print ("result: '%s' with %d%% confidence" % (label, confidence))

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Quick Draw!")

FPS = pygame.time.Clock()

BLACK = (30, 30, 30)
LIGHT_BLUE = (220, 235, 255)

title_font = pygame.font.SysFont("arial", 60, bold=True)
button_font = pygame.font.SysFont("arial", 28)
prompt_font = pygame.font.SysFont("arial", 36)

title_screen = functions.Menus(screen, title_font, BLACK, LIGHT_BLUE, "Quick, Draw!")
game_screen = functions.Menus(screen, prompt_font, BLACK, LIGHT_BLUE, "")
results_screen = functions.Menus(screen, prompt_font, BLACK, LIGHT_BLUE, "")

prompts = ["SPOON", "MONITOR", "ICE CREAM", "TREE", "CLOUD", "BOAT", "BED", "BASKETBALL", "TANK", "PACMAN", "PANTS"]
current_prompt = random.choice(prompts)

TITLE = "title"
GAME = "game"
RESULT = "result"
game_state = TITLE

drawing = False

running = True
while running:

    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False

        if game_state == TITLE:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if title_screen.start_button.rect.collidepoint(event.pos):
                    game_state = GAME

        elif game_state == GAME:
            if event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP, pygame.MOUSEMOTION):
                game_screen.canvas.handle_drawing(event, BLACK)

            if event.type == pygame.MOUSEBUTTONDOWN:
                if game_screen.clear_button.rect.collidepoint(event.pos):
                    game_screen.canvas.clear_canvas()
                elif game_screen.submit_button.rect.collidepoint(event.pos):
                    game_screen.canvas.submit_drawing(current_prompt)

                    
                    demo = myproject.prediction(f"submissions/{current_prompt}.png")
                    prediction_label = demo["class_name"]
                    prediction_confidence = demo["confidence"]

                    results_screen.text = current_prompt
                    results_screen.draw_result_screen(current_prompt, prediction_label, prediction_confidence)
                    game_state = RESULT
                    
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                game_screen.canvas.clear_canvas()
            if event.key == pygame.K_s:
                game_screen.canvas.submit_drawing(current_prompt)

    if game_state == TITLE:
        title_screen.draw_title_screen()

    elif game_state == GAME:
        game_screen.text = current_prompt
        game_screen.draw_game_screen()

    elif game_state == RESULT:
        results_screen.draw_result_screen(current_prompt, prediction_label, prediction_confidence)
        if event.type == pygame.MOUSEBUTTONDOWN:
            if results_screen.next_button.rect.collidepoint(event.pos):
                current_prompt = random.choice(prompts)
                game_screen.canvas.clear_canvas()
                game_state = GAME
        
    pygame.display.update()
    FPS.tick(120)
