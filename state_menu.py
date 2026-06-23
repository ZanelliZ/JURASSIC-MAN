from state_gen import StateGen
from pplay.sprite import *
from pplay.gameimage import *

class StateMenu(StateGen):
    def __init__(self, manager):
        super().__init__(manager)
        self.image = GameImage("fundo.png")
        
        pygame.mixer.quit()
        pygame.mixer.pre_init(44100, -16, 2, 4096) 
        pygame.mixer.init() 
        pygame.mixer.music.load("musica_menu.ogg") 
        pygame.mixer.music.play(-1)
    
        self.btn_story = Sprite("btn_story.png")
        self.btn_story1 = Sprite("btn_story1.png")
        #self.btn_endless = Sprite("btn_endless.png")
        #self.btn_endless1 = Sprite("btn_endless1.png" )
        self.btn_sair = Sprite("btn_sair.png")
        self.btn_sair1 = Sprite("btn_sair1.png")

        
        larg = self.manager.janela.width/2 - self.btn_story.width/2
        
        self.btn_story.set_position(larg, 200)
        self.btn_story1.set_position(larg, 200)
       #self.btn_endless.set_position(larg, self.btn_story.y + 125)
        #self.btn_endless1.set_position(larg, self.btn_story.y + 125)
        self.btn_sair.set_position(larg, self.btn_story.y + 125)
        self.btn_sair1.set_position(larg, self.btn_story.y + 125)

    def update(self):
        mouse = self.manager.mouse
        if(mouse.is_over_object(self.btn_story) and mouse.is_button_pressed(1)):
            from state_dificuldades import StateDificuldades
            self.manager.new_state(StateDificuldades(self.manager))

        #elif(mouse.is_over_object(self.btn_endless1) and mouse.is_button_pressed(1)):
            #pass
            
        elif(mouse.is_over_object(self.btn_sair) and mouse.is_button_pressed(1)):
            self.manager.encerrar()

    def draw(self):
        self.image.draw()
        if self.manager.mouse.is_over_object(self.btn_story):
            self.btn_story1.draw()
        else:
            self.btn_story.draw()

        #if self.manager.mouse.is_over_object(self.btn_endless):
            #self.btn_endless1.draw()
        #else:
            #self.btn_endless.draw()

        if self.manager.mouse.is_over_object(self.btn_sair):
            self.btn_sair1.draw()
        else:
            self.btn_sair.draw()