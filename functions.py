import pygame as py

class Button:
    def __init__(self, x, y, screen, width, height, bttncolor, text, txtcolor, font):
        self.rect = py.Rect(x, y, width, height)
        self.bttncolor = bttncolor
        self.txtcolor = txtcolor
        self.text = text
        self.screen = screen
        self.font = font

    def draw_button(self):
        py.draw.rect(self.screen, self.bttncolor, self.rect, border_radius=10)
        label = self.font.render(self.text, True, self.txtcolor)
        self.screen.blit(label,(self.rect.centerx - label.get_width() // 2,self.rect.centery - label.get_height() // 2))


class Canvas:
    def __init__(self, screen, x, y, width, height, color):
        self.screen = screen
        self.color = color
        self.canvas = py.Surface((width, height))
        self.canvas.fill(self.color)
        self.rect = py.Rect(x, y, width, height)
        self.drawing = False
        self.last_pos = None

    def draw_canvas(self):
        py.draw.rect(self.screen, (0, 0, 0), self.rect, 3)
        self.screen.blit(self.canvas, (self.rect.x, self.rect.y))

    def clear_canvas(self):
        self.canvas.fill(self.color)

    def handle_drawing(self, event, BLACK):
        if event.type == py.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.drawing = True

                mx, my = event.pos
                cx = mx - self.rect.x
                cy = my - self.rect.y

                self.last_pos = (cx, cy)

        elif event.type == py.MOUSEBUTTONUP:
            self.drawing = False
            self.last_pos = None

        elif event.type == py.MOUSEMOTION:
            if self.drawing:
                mx, my = event.pos
                cx = mx - self.rect.x
                cy = my - self.rect.y
                current_pos = (cx, cy)

                py.draw.line(self.canvas,BLACK,self.last_pos,current_pos,10)
                py.draw.circle(self.canvas, BLACK, current_pos, 5)
                self.last_pos = current_pos

    def submit_drawing(self, current_prompt):
        filename = f"submissions/{current_prompt}.png"
        py.image.save(self.canvas, filename)
        print(f"Drawing saved as: {filename}")


class Menus:
    def __init__(self, screen, font, txtcolor, bckcolor, text):
        self.screen = screen
        self.width, self.height = screen.get_size()
        self.font = font
        self.txtcolor = txtcolor
        self.bckcolor = bckcolor
        self.text = text
        
        self.start_button = Button(self.width // 2 - 120, 420, screen, 240, 70, (0, 128, 255), "Start", (255, 255, 255), font)
        self.clear_button = Button(150, 660, screen, 170, 40, (255, 0, 0), "Clear", (255, 255, 255), font)
        self.submit_button = Button(680, 660, screen, 170, 40, (0, 255, 0), "Submit", (255, 255, 255), font)
        self.next_button = Button(self.width // 2 - 120, 550, screen, 240, 70, (0, 128, 255), "Next", (255, 255, 255), font)
        self.canvas = Canvas(self.screen,150, 120, 700, 500, (255, 255, 255))

    def draw_title_screen(self):
        self.screen.fill(self.bckcolor)
        title_text = self.font.render(f"Welcome to {self.text}", True, self.txtcolor)
        self.screen.blit(title_text,(self.width // 2 - title_text.get_width() // 2,180))
        self.start_button.draw_button()

    def draw_game_screen(self):
        self.screen.fill(self.bckcolor)
        prompt_text = self.font.render(f"Draw: {self.text}",True,self.txtcolor)
        self.screen.blit(prompt_text, (40, 40))
        self.canvas.draw_canvas()
        self.clear_button.draw_button()
        self.submit_button.draw_button()
        
    def draw_result_screen(self, wanted, guessed, confidence):
        self.screen.fill(self.bckcolor)
        
        title = self.font.render("AI Results", True, self.txtcolor)
        self.screen.blit(title, (self.width//2 - title.get_width()//2, 120))
        wanted_text = self.font.render(f"You were asked to draw: {wanted}", True, self.txtcolor)
        self.screen.blit(wanted_text, (self.width//2 - wanted_text.get_width()//2, 250))
        
        guess_text = self.font.render(f"AI guessed: {guessed}", True, self.txtcolor)
        self.screen.blit(guess_text, (self.width//2 - guess_text.get_width()//2, 330))
        confidence_text = self.font.render(f"Confidence: {confidence}%",True,self.txtcolor)
        self.screen.blit(confidence_text, (self.width//2 - confidence_text.get_width()//2, 410))
        
        self.next_button.draw_button()