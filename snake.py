import pygame as pg
import random as rd
#inicializar 
pg.init()

tamanho_tela =(800,800)
tela = pg.display.set_mode(tamanho_tela)
pg.display.set_caption("SNAKE GAME")

tamanho_fruta = 15
tamanho_cobra = 15

fruta = pg.Rect(385,385,tamanho_fruta,tamanho_fruta)
cobra = pg.Rect(0,200,50,tamanho_cobra)

cores ={
    "amarelo": (255,255,0),
    "verde": (0,255,0),
    "preta": (0,0,0)
}
fim_de_jogo= False
pontuacao = 0
movimento_cobra = [40,10]

#criar funções do jogo
def gerar_fruta():
    x = rd.randint(0, 799)
    y = rd.randint(0, 799)
    return pg.Rect(x,y,tamanho_fruta,tamanho_fruta)

nv_fruta = gerar_fruta()

def desenhar_fruta(nv_fruta):
     return pg.draw.rect(tela,cores["amarelo"],nv_fruta)

def desenhar_cobra():
    x = 10
    cobra_atualizada = pg.Rect(0,200,50+x,tamanho_cobra)
    return cobra_atualizada
      
tamanho_novo_cobra = desenhar_cobra()

def novo_tamanho_cobra(tamanho_novo_cobra):
    return pg.draw.rect(tela,cores["verde"],tamanho_novo_cobra)

def desenhar_inicial():
    pg.draw.rect(tela,cores["amarelo"],fruta)
    pg.draw.rect(tela,cores["verde"],cobra)


#movimentos

def movimentar_cobra_lados():
       if evento.type == pg.KEYDOWN:
           if evento.key == pg.K_DOWN:
               cobra.y = cobra.y + movimento_cobra[1]
           if evento.key == pg.K_UP:
               cobra.y = cobra.y - movimento_cobra[1]

def movimento_cobra_automatica():
   return cobra.x + 40
  

      
def movimento_cobra_automatica02(cobra_rodando):
    return cobra_rodando.x + 40

posicao = movimento_cobra_automatica()

#tela_rodando é tela inicial
# if tela_rodando =! tela_nova
#   tela.fill(cores)
#   dentro_da_tela = pg.draw.rect()
#   dentro_da_tela = tela_nova 
#   novo_movimento = movimentar_cobra_automatica(tela_nova)
#   pg.draw.rect(tela,cores["verde"],tela_nova)

 #cobra = pg.Rect(0,200,50,tamanho_cobra)
  
#if cobra == cobra rodando
       #tela.fill()
       #cobra_rondando = def movimento_cobra_automatica(cobra):
                           #return cobra.x + 40
  #pg.draw.rect(tela,cores["verde"],cobra)
 #else:
      #tela.fill()
      #cobra rodando = movimento_cobra_automatica02(cobra_rodando):
                           #return cobra_rodando.x + 40
      #pg.draw.rect(tela,cores["verde"],cobra_rodando)

# 
#
#










#fim das funções 

# desenhar coisas na tela
tela.fill(cores["preta"])

#criar loop infinito
clock = pg.time.Clock()

while not fim_de_jogo:

    for evento in pg.event.get():
        if evento.type == pg.QUIT:
            fim_de_jogo = True

    
    cobra.x += 5
    movimentar_cobra_lados()
    if cobra.colliderect(fruta):
        
        cobra.width += 15
        tela.fill(cores["preta"])
        fruta = gerar_fruta()
       
        pg.draw.rect(tela,cores["amarelo"],fruta)

    if cobra.x > 800:
        cobra.x = -cobra.width

    
    tela.fill(cores["preta"])
    pg.draw.rect(tela, cores["verde"], cobra)
    pg.draw.rect(tela,cores["amarelo"],fruta)
    pg.display.flip()

    clock.tick(60)

pg.quit()

