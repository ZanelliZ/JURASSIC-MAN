from state_gen import StateGen
from pplay.sprite import *
from pplay.gameimage import *
import time

class StateStory(StateGen):
    def __init__(self, manager, dificuldade):
        super().__init__(manager)
        self.image = GameImage("fundo.png")
        
        self.dificuldade = dificuldade
        print(self.dificuldade)
        self.btn_ch1 = Sprite("btn_ch1.png")
        self.btn_ch2 = Sprite("btn_ch2.png")
        self.btn_ch3 = Sprite("btn_ch3.png")
        self.btn_voltar = Sprite("btn_voltar.png")
        
        larg = self.manager.janela.width/2 - self.btn_ch1.width/2
        
        self.btn_ch1.set_position(larg, 200)
        self.btn_ch2.set_position(larg, self.btn_ch1.y + 125)
        self.btn_ch3.set_position(larg, self.btn_ch2.y + 125)
        self.btn_voltar.set_position(larg, self.btn_ch3.y + 125)
        
        time.sleep(0.3)

    def update(self):
        if(self.manager.teclado.key_pressed("ESC")):
            from state_dificuldades import StateDificuldades
            self.manager.new_state(StateDificuldades(self.manager))
            
        if(self.manager.mouse.is_over_object(self.btn_ch1) and self.manager.mouse.is_button_pressed(1)):
            from state_jogar import StateJogar
            self.manager.new_state(StateJogar(self.manager, self.dificuldade, 1))
            
        if(self.manager.mouse.is_over_object(self.btn_ch2) and self.manager.mouse.is_button_pressed(1)):
            from state_jogar import StateJogar
            self.manager.new_state(StateJogar(self.manager, self.dificuldade, 2))
            
        if(self.manager.mouse.is_over_object(self.btn_ch3) and self.manager.mouse.is_button_pressed(1)):
            from state_jogar import StateJogar
            self.manager.new_state(StateJogar(self.manager, self.dificuldade, 3))
            
        if(self.manager.mouse.is_over_object(self.btn_voltar) and self.manager.mouse.is_button_pressed(1)):
            from state_dificuldades import StateDificuldades
            self.manager.new_state(StateDificuldades(self.manager))

    def draw(self):
        self.image.draw()
        self.btn_ch1.draw()
        self.btn_ch2.draw()
        self.btn_ch3.draw()
        self.btn_voltar.draw()