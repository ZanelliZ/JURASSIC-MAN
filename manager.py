from pplay.window import *
from pplay.gameimage import *

class GameManager():
    def __init__(self):
        self.janela = Window(1344, 750)
        self.teclado = self.janela.get_keyboard()
        self.mouse = self.janela.get_mouse()
        
        from state_menu import StateMenu
        self.state = StateMenu(self) #Estado inicial começa no Menu
        
    def new_state(self, new_state):
        self.state = new_state 
    def run(self):
        while True:
            self.state.update()
            self.state.draw()
            self.janela.update()
    def encerrar(self):
        self.janela.close() #único jeito que encontrei de fechara window
        
jogo = GameManager()
jogo.run()