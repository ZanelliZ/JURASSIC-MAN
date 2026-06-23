from state_gen import StateGen
from pplay.sprite import *
from pplay.gameimage import *
import time

class StateModos(StateGen):
    def __init__(self, manager):
        super().__init__(manager)
        self.image = GameImage("fundo.png")
        
        self.btn_story = Sprite("story.png")
        self.btn_endless = Sprite("endless.png")
        self.btn_free = Sprite("free.png")
        self.btn_voltar = Sprite("menu_principal.png")
        
        larg = self.manager.janela.width/2 - self.btn_story.width/2
        
        self.btn_story.set_position(larg, 125)
        self.btn_endless.set_position(larg, self.btn_story.y + 125)
        self.btn_free.set_position(larg, self.btn_endless.y + 125)
        self.btn_voltar.set_position(larg, self.btn_free.y + 125)
        
        time.sleep(0.3)

    def update(self):

        if(self.manager.teclado.key_pressed("ESC")):
            from state_menu import StateMenu
            self.manager.new_state(StateMenu(self.manager))
            
        if(self.manager.mouse.is_over_object(self.btn_story) and self.manager.mouse.is_button_pressed(1)):
            from state_dificuldades import StateDificuldades
            self.manager.new_state(StateDificuldades(self.manager))
        if(self.manager.mouse.is_over_object(self.btn_endless) and self.manager.mouse.is_button_pressed(1)):
            from state_story import StateEndless
            self.manager.new_state(StateEndless(self.manager))
        if(self.manager.mouse.is_over_object(self.btn_free) and self.manager.mouse.is_button_pressed(1)):
            from state_story import StateFree
            self.manager.new_state(StateFree(self.manager))
        if(self.manager.mouse.is_over_object(self.btn_voltar) and self.manager.mouse.is_button_pressed(1)):
            from state_menu import StateMenu
            self.manager.new_state(StateMenu(self.manager))

    def draw(self):
        self.image.draw()
        self.btn_story.draw()
        self.btn_endless.draw()
        self.btn_free.draw()
        self.btn_voltar.draw()