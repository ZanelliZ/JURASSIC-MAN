import time
import pygame
from state_gen import StateGen
from pplay.sprite import *
from pplay.gameimage import *

class StateDificuldades(StateGen):
    def __init__(self, manager):
        super().__init__(manager)
        
        self.image = GameImage("fundo.png")
        self.options = [
            Sprite("btn_facil.png"),
            Sprite("btn_medio.png"),
            Sprite("btn_dificil.png"),
            Sprite("btn_voltar.png")
            ]
        
        larg = self.manager.janela.width/2 - self.options[0].width/2
        
        self.options[0].set_position(larg, 200)
        self.options[1].set_position(larg, self.options[0].y + 125)
        self.options[2].set_position(larg, self.options[1].y + 125)
        self.options[3].set_position(larg, self.options[2].y + 125)
        
        time.sleep(0.3) 
        
    def update(self):
        teclado = self.manager.teclado
        mouse = self.manager.mouse
        
        if(self.manager.teclado.key_pressed("ESC")):
            from state_menu import StateMenu
            self.manager.new_state(StateMenu(self.manager))
            
        # O laço for deixa o código muito mais escalável do que vários "if"s
        for index, btn in enumerate(self.options):
            if mouse.is_over_object(btn) and mouse.is_button_pressed(1):
                if(index == 3):
                    from state_menu import StateMenu
                    self.manager.new_state(StateMenu(self.manager))
                    break
                else:
                    from state_story import StateStory
                    self.manager.new_state(StateStory(self.manager, index+1))
                    break
    def draw(self):
        self.image.draw()
        for option in self.options:
            option.draw()