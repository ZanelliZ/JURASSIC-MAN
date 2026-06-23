from state_gen import StateGen
from pplay.sprite import *
from pplay.gameimage import *
import pygame
from gen_chunks import gen_chunks
from build_chunk import build_chunk
import time

class CamadaParallax:
    def __init__(self, caminho_img, fator_vel, janela_largura, pos_y=0): 
        self.img1 = GameImage(caminho_img)
        self.img2 = GameImage(caminho_img)
        
        self.fator = float(fator_vel)
        self.janela_largura = janela_largura
        
        self.true_x1 = 0.0
        self.true_x2 = float(self.img1.width)
        
        self.img1.set_position(self.true_x1, pos_y)
        self.img2.set_position(self.true_x2, pos_y)

    def update(self, scroll_speed_base, dt):
        vel_real = scroll_speed_base * self.fator
        
        self.true_x1 -= vel_real * dt
        self.true_x2 -= vel_real * dt

        if self.true_x1 <= -self.img1.width:
            self.true_x1 += self.img1.width * 2
            
        if self.true_x2 <= -self.img2.width:
            self.true_x2 += self.img2.width * 2

        self.img1.x = self.true_x1
        self.img2.x = self.true_x2

    def draw(self):
        self.img1.draw()
        self.img2.draw()

class OwenHUD():
    def __init__(self, janela, dificuldade):
        self.janela = janela
        self.dificuldade = dificuldade
        self.x = 20
        self.y = 20
        self.width = 300
        self.height = 30

    def draw(self, estamina):
        if self.dificuldade == 3:
            return

        # 1. Fundo da barra (Cinza escuro)
        pygame.draw.rect(self.janela.screen, (50, 50, 50), (self.x, self.y, self.width, self.height))
    
        cor = (255, 0, 0) if estamina < 20 else (153, 255, 51)
        
        # 3. Barra preenchida (Proporcional)
        fill_width = (estamina / 100) * self.width
        if fill_width > 0:
            pygame.draw.rect(self.janela.screen, cor, (self.x, self.y, fill_width, self.height))
        
        # 4. Linha de Marcação dos 20 de Estamina
        # Dificuldade 1 (Fácil): Mostra a linha de ajuda
        if self.dificuldade == 1:
            marca_x = self.x + (0.20 * self.width)
            pygame.draw.line(self.janela.screen, (255, 255, 255), (marca_x, self.y), (marca_x, self.y + self.height), 3)
        
        # 5. Borda preta
        pygame.draw.rect(self.janela.screen, (0, 0, 0), (self.x, self.y, self.width, self.height), 3)
    
class PursuitHUD():
    def __init__(self, janela, dificuldade, d_max):
        self.janela = janela
        self.dificuldade = dificuldade
        self.d_max = d_max
        
        # Carrega os ícones
        self.icon_green = Sprite("pursuit_icon_easy.png")
        self.icon_yellow = Sprite("pursuit_icon_mediun.png")
        self.icon_red = Sprite("pursuit_icon_hard.png")

        # Geometria da Barra Inferior
        self.bar_width = 600
        self.bar_height = 10
        self.bar_x = (self.janela.width - self.bar_width) / 2
        self.bar_y = self.janela.height - 40 # Margem inferior
        
    def draw(self, d_rex):
        # Dificuldade 3: Fica tudo às cegas
        if self.dificuldade == 3:
            return
            
        # Define a cor do ícone baseado na distância
        if d_rex < self.d_max / 4:
            icone_atual = self.icon_red
        elif d_rex < self.d_max / 2:
            icone_atual = self.icon_yellow
        else:
            icone_atual = self.icon_green
            
        # Dificuldade 2: Mostra SÓ o ícone piscando no canto da tela (Sem a barra de medição)
        if self.dificuldade == 2:
            icone_atual.x = self.janela.width - icone_atual.width - 20
            icone_atual.y = self.janela.height - icone_atual.height - 20
            icone_atual.draw()
            
        # Dificuldade 1: HUD Completa (Barra + Owen + Rex se aproximando)
        elif self.dificuldade == 1:
            # 1. Desenha a trilha (linha de fundo)
            pygame.draw.rect(self.janela.screen, (100, 100, 100), (self.bar_x, self.bar_y, self.bar_width, self.bar_height))
            
            # 2. Desenha o Owen (Bolota Azul na ponta direita)
            owen_cx = self.bar_x + self.bar_width
            owen_cy = self.bar_y + (self.bar_height / 2)
            pygame.draw.circle(self.janela.screen, (0, 150, 255), (int(owen_cx), int(owen_cy)), 15)
            pygame.draw.circle(self.janela.screen, (255, 255, 255), (int(owen_cx), int(owen_cy)), 15, 2) # Bordinha branca
            
            # 3. Calcula a posição do Rex na barra
            # Se d_rex = d_max, proporção = 0 (Ponta esquerda). Se d_rex = 0, proporção = 1 (Ponta direita/Morte)
            proporcao = 1 - (d_rex / self.d_max)
            proporcao = max(0, min(1, proporcao)) # Garante que o ícone não saia da barra
            
            rex_cx = self.bar_x + (self.bar_width * proporcao)
            
            # 4. Desenha o ícone do Rex centralizado no ponto calculado
            icone_atual.x = rex_cx - (icone_atual.width / 2)
            icone_atual.y = owen_cy - (icone_atual.height / 2)
            icone_atual.draw()
    
class Element(Sprite):
    def __init__(self, img, x, y):
        super().__init__(img)
        self.set_position(x, y)
        
class Cookie(Element):
    def __init__(self, janela, x, y):
        super().__init__("cookie.png", x, y)
        
class Water(Element):
    def __init__(self, janela, x, y):
        super().__init__("water.png", x, y)
        
class Mud(Element):
    def __init__(self, janela, x, y):
        super().__init__("mud.png", x, y) 
        
class Owen(Sprite):
    def __init__(self, janela, pulo):
        super().__init__("owen_sheet.png", 6)
        self.som_pulo = pulo
        self.set_position(200, janela.height - self.height - 125)
        
        self.vx = 200
        self.vy = 0
        self.flying = False
        self.estamina = 100
        self.is_tired = False
        self.in_mud = False
        
        self.estado_animacao = "normal"
        
        self.set_sequence_time(0, 5, 800, True) 
        
    def update(self, teclado, dt):
        
        if(self.flying):
            self.vy += 1800*dt
            self.y += self.vy*dt
        
            if(self.y >= 505):
                self.y = 505
                self.flying = False
                self.vy = 0
            
        else:
            if(self.in_mud):
                if(teclado.key_pressed("LEFT_SHIFT") and not self.is_tired):
                    self.vx = 200
                    self.estamina -= 20 * dt
                elif self.estamina > 0:
                    self.vx = 100
                    self.estamina -= 5 * dt
                        
                else:
                    self.vx = 50
                    
                if(self.estamina <= 0):
                    self.is_tired = True
                    
            else:
                if(teclado.key_pressed("LEFT_SHIFT") and not self.is_tired):
                    self.vx = 400
                    self.estamina -= 20 * dt
                    if(self.estamina <= 0):
                        self.is_tired = True
                
                else:
                    self.vx = 200
                    self.estamina += 10 * dt
                    if(self.estamina >= 20):
                        self.is_tired = False
                #Quero que pule apenas se vx = 400 tbm
                if(teclado.key_pressed("SPACE") and self.estamina >= 20 and self.vx == 400):
                    self.estamina -= 20
                    self.vy = -800
                    self.flying = True
                    if(self.estamina <= 0):
                        self.is_tired = True   
            
        self.estamina = max(0, min(100, self.estamina))
        
        novo_estado = ""
        
        if self.flying:
            novo_estado = "pulando"
        elif self.vx == 400:
            novo_estado = "sprint"
        elif self.vx <= 100:
            novo_estado = "lento"
        else:
            novo_estado = "normal"
            
        # Só atualiza os tempos se o estado do Owen mudou (para não resetar o frame a cada milissegundo)
        if novo_estado != self.estado_animacao:
            self.estado_animacao = novo_estado
            
            if self.estado_animacao == "sprint":
                self.set_sequence_time(0, 5, 250, True) # Pernas muito rápidas
            elif self.estado_animacao == "normal":
                self.set_sequence_time(0, 5, 450, True) # Corrida média
            elif self.estado_animacao == "lento":
                self.set_sequence_time(0, 5, 900, True) # Esforço na lama/cansado
            elif self.estado_animacao == "pulando":
                self.set_curr_frame(3) # Trava em um frame específico (ex: o 3º) com as pernas abertas
                
        if not self.flying:
            super().update()
    
class Rex(Sprite):
    def __init__(self, janela, dificuldade):
        super().__init__("rex.png")
        self.set_position(-5000 + (500 * dificuldade), janela.height - self.height - 125)
        self.vx = 200 + (50 * dificuldade) #220 + (40 * dificuldade)
        
    def update(self, dt, vx_alvo, pos_alvo):
        self.x += (self.vx - vx_alvo)*dt
        if(self.x + self.width - 350 >= pos_alvo):
            return True
        return False

class StateJogar(StateGen):
    def __init__(self, manager, dificuldade, chapter):
        super().__init__(manager)
        
        self.dificuldade = dificuldade
        self.chapter = chapter
        
        self.time_context = 5
        self.active = False
        
        self.context = [
        GameImage("context1.png"),
        GameImage("context2.png"),
        GameImage("context3.png")
         ]
        
        # 1. Carrega os Efeitos Sonoros (SFX)
        self.som_pulo = pygame.mixer.Sound("pulo.wav")
        self.recompensa = pygame.mixer.Sound("recompensa.wav")
        self.som_lama = pygame.mixer.Sound("lama.wav")
        self.recompensa.set_volume(0.6) 
        
        if self.chapter == 1:
            self.musica_normal = "musica5.ogg"
        elif self.chapter == 2:
            self.musica_normal = "musica5.ogg"
        elif self.chapter == 3:
            self.musica_normal = "musica4.ogg"
            
        self.musica_tensa = "musica3.ogg" 
        self.estado_musica = "normal"
        
        self.owen = Owen(self.manager.janela, self.som_pulo)
        self.rex = Rex(self.manager.janela, dificuldade)
        
        self.owen_hud = OwenHUD(self.manager.janela, dificuldade)
        self.pursuit_hud = PursuitHUD(self.manager.janela, dificuldade, abs(self.rex.x))
        
        self.cenario_parallax = []
        
        # --- CARREGAMENTO DO CENÁRIO POR FASE ---
        if self.chapter == 1:
            self.cenario_parallax = [
                # Arquivo, Fator de Velocidade, Largura da Janela
                CamadaParallax("img13.png",  0.01, self.manager.janela.width),
                CamadaParallax("img12.png",  0.03, self.manager.janela.width),
                CamadaParallax("img11.png",  0.8, self.manager.janela.width),
                CamadaParallax("img14.png", 1.0, self.manager.janela.width, 600)
            ]
            #self.parede_paddock = GameImage("paddoc.png") 
            #self.parede_paddock.set_position(0, 0)
            
        elif self.chapter == 2:
            self.cenario_parallax = [
               CamadaParallax("img17.png", 0.01, self.manager.janela.width),
               CamadaParallax("img18.png", 0.3, self.manager.janela.width),
               CamadaParallax("img19.png", 0.8, self.manager.janela.width),
               CamadaParallax("img16.png", 1.0, self.manager.janela.width, 600)
            ]
            
        elif self.chapter == 3:
            self.cenario_parallax = [
                CamadaParallax("img20.png", 0.01, self.manager.janela.width),
                CamadaParallax("img21.png", 0.3, self.manager.janela.width),
                CamadaParallax("img22.png", 0.8, self.manager.janela.width,135),
                CamadaParallax("img23.png", 1.0, self.manager.janela.width, 600)
            ]
            
        #(vx_rex, d_max, d_min, qtd_chunks=1, chapter=None, use_random=False, k=0, estamina=100, is_tired=False)
        #self.BigChunk = gen_chunks(self.rex.vx, 4000 * self.dificuldade, 800 - (200 * self.dificuldade), 15, chapter)
        
        d_min_calculado = 5 * self.rex.vx
        d_max_calculado = 5000 - 500 * self.dificuldade

        self.BigChunk = gen_chunks(
            vx_rex=self.rex.vx,
            d_max=d_max_calculado,
            d_min=d_min_calculado,
            qtd_chunks=15,
            chapter=chapter)
        
        print(self.BigChunk)
        self.BigChunk_idx = 0
        self.BigChunk_tail = 1344
        
        self.muds = []
        self.waters = []
        self.cookies = []
            
    def update(self):
        dt = self.manager.janela.delta_time()
        teclado = self.manager.teclado
        janela = self.manager.janela
        
        if(self.time_context >= 0):
            self.time_context -= dt
            return
        elif(not self.active):
            pygame.mixer.quit()
            pygame.mixer.pre_init(44100, -16, 2, 4096) 
            pygame.mixer.init()
            pygame.mixer.music.load(self.musica_normal)
            pygame.mixer.music.play(-1)
            self.active = True
            
        
        #end of the game
        #May we can vary the length of the chapter in future, so it depends of qtd_chunks*2000+1344-200
        #if(self.owen.x >= 31144):
            #pass
        
        if(teclado.key_pressed("ESC")):
            pygame.mixer.quit()
            pygame.mixer.pre_init(44100, -16, 2, 4096) 
            pygame.mixer.init() 
            pygame.mixer.music.load("musica_menu.ogg") 
            pygame.mixer.music.play(-1)
            from state_menu import StateMenu
            self.manager.new_state(StateMenu(self.manager))
            return
        
        self.owen.update(teclado, dt)
        
        scroll_speed = self.owen.vx
        
        self.BigChunk_tail -= scroll_speed * dt
        if(self.BigChunk_tail <= 1344):
            muds_coords, waters_coords, cookies_coords = build_chunk(self.BigChunk[self.BigChunk_idx], self.BigChunk_tail)
            self.muds.extend([Mud(self.manager.janela, x, y) for x, y in muds_coords])
            self.waters.extend([Water(self.manager.janela, x, y) for x, y in waters_coords])
            self.cookies.extend([Cookie(self.manager.janela, x, y) for x, y in cookies_coords])
            self.BigChunk_tail += 2000
            self.BigChunk_idx += 1
            self.BigChunk_idx %= 15
        
        self.owen.in_mud = False
        for mud in self.muds[:]:
            mud.x -= scroll_speed * dt
            if self.owen.collided(mud):
                #if not self.owen.in_mud: 
                    #self.som_lama.play() barulho doido kkk
                self.owen.in_mud = True
            elif mud.x < -mud.width:
                self.muds.remove(mud)
                
        for water in self.waters[:]:
            water.x -= scroll_speed * dt
            if self.owen.collided(water):
                self.recompensa.play() # Toca o som! Muito feito o som rssrs
                self.owen.estamina += 50
                self.owen.is_tired = False
                self.waters.remove(water)
            elif water.x < -water.width:
                self.waters.remove(water)
                
        for cookie in self.cookies[:]:
            cookie.x -= scroll_speed * dt
            if self.owen.collided(cookie):
                self.recompensa.play() # Toca o som!
                self.owen.estamina += 100
                self.owen.is_tired = False
                self.cookies.remove(cookie)
            elif cookie.x < -cookie.width:
                self.cookies.remove(cookie)
        
        # Atualiza as camadas infinitas de trás
        for camada in self.cenario_parallax:
            camada.update(scroll_speed, dt)
            
        fim_jogo = self.rex.update(dt, scroll_speed, self.owen.x)
        if(fim_jogo):
            from state_menu import StateMenu
            self.manager.new_state(StateMenu(self.manager))
        
    def draw(self):
        if(self.time_context >= 0):
            self.context[self.chapter-1].draw()
            return
        
        self.manager.janela.set_background_color((0,128,0))
        
        for camada in self.cenario_parallax:
            camada.draw()
            
        self.owen.draw()
        #pygame.draw.rect(self.manager.janela.screen, (0, 255, 0), (self.owen.x, self.owen.y, self.owen.width, self.owen.height), 2)
    
        for mud in self.muds:
            mud.draw()
           #pygame.draw.rect(self.manager.janela.screen, (255, 0, 0), (mud.x, mud.y, mud.width, mud.height), 2)
        for water in self.waters:
            water.draw()
            #pygame.draw.rect(self.manager.janela.screen, (0, 0, 255), (water.x, water.y, water.width, water.height), 2)
        for cookie in self.cookies:
            cookie.draw()
            #pygame.draw.rect(self.manager.janela.screen, (255, 255, 0), (cookie.x, cookie.y, cookie.width, cookie.height), 2)
            
        self.rex.draw()
        #pygame.draw.rect(self.manager.janela.screen, (255, 0, 255), (self.rex.x, self.rex.y, self.rex.width, self.rex.height), 2)
        
        self.owen_hud.draw(self.owen.estamina)
        # Calcula a distância em tempo real (Frente do Rex até as Costas do Owen)
        distancia_rex = self.owen.x - (self.rex.x + self.rex.width - 150)
        self.pursuit_hud.draw(distancia_rex)
        limite_tensao = 2000 # Distância para a música ficar tensa
        limite_seguranca = 2880 # Distância para a música voltar ao normal
        
        # Se o Rex encostou e a música atual é a normal, muda para a tensa!
        if distancia_rex < limite_tensao and self.estado_musica == "normal":
            self.estado_musica = "tensa"
            pygame.mixer.music.load(self.musica_tensa)
            pygame.mixer.music.play(-1)
            
        # Se o Owen correu muito, despistou o Rex e a música ainda estava tensa, volta para a normal!
        elif distancia_rex > limite_seguranca and self.estado_musica == "tensa":
            self.estado_musica = "normal"
            pygame.mixer.music.load(self.musica_normal)
            pygame.mixer.music.play(-1)