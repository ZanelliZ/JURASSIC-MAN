import time
from simulate_pack import simulate_pack
import json
import random

def find_best_chunk(sample, d_rex, d_ideal, vx_rex, estamina, is_tired):
    
    human_marge = 200
    
    confort_marge = 100
    
    best_chunk = None
    lowest_score = float('inf')
    best_estamina = 0
    best_d_rex = 0
    best_is_tired = False
    trash = False
    
    for chunk in sample:
        test_d_rex = d_rex
        garbage_s_min = 100
        test_estamina = estamina
        test_is_tired = is_tired
        
        for pack_id in chunk["chunk"]:
            pack_time, test_estamina, garbage_s_min, test_is_tired = simulate_pack(test_estamina, garbage_s_min, test_is_tired, pack_id)
            test_d_rex += 500 - (pack_time * vx_rex)
        
            if(test_d_rex <= human_marge):
                trash = True
                break
    
        if(trash):
            continue
    
        #score = abs(test_d_rex - d_ideal)
        score = abs(test_d_rex - (d_ideal + confort_marge))
    
        if(score < lowest_score):
            lowest_score = score
            best_is_tired = test_is_tired
            best_estamina = test_estamina
            best_d_rex = test_d_rex
            best_chunk = chunk
    
    return best_chunk, best_d_rex, best_estamina, best_is_tired

def gen_chunks(vx_rex, d_max, d_min, qtd_chunks, chapter):
    
    with open("database_fases.json", "r") as arquivo:
        chunks_db = json.load(arquivo)
        
    is_tired = False
    estamina = 47.8 #import to note this is not 100 because the chunks starts at 1344px, in the screen
    chunks = []
    d_rex = d_max
    history = [(estamina, d_rex, is_tired)]
    
    start_algorithmn = time.time()
    
    i = 1
    while i <= qtd_chunks:
        
        #Agora queremos fazer um d_ideal da seguinte forma:
            #Ao invés de afunilar o d_rex_incial (que start = d_max), e vai sendo forçado pelo algoritmo à atingir d_min
            #Pensei na experiência do jogador. Não temos randomicidade para permitir folgas no abs(d_rex - d_ideal) com randomicidade de um bo número de amostras
            #Além disso, pensei em fazer diferente de afunilar, mas talvez uma espécie de punição de erro²
            #Ou seja, o jogador inicializa num d_medium = (d_max+d_min)/2, e que, ao longo do tempo, isso permita 
            #que através do abs(d_rex - d_ideal) o algoritmo possa ter randomicidade de erro, e não apenas a randomicidade de amostras
            #Resumindo:
                #In StateJogar, d_max and d_min are pre_determineteds by "dificuldade" * k, k a any number. The higher the "k", the less punitive will be the algorithm with the organic errorness of the player. The lower the "k", the most punitive.
                #d_max = ?; d_min = ?
                #d_ideal = (d_max + d_min)/2
                #The category_sample is choiced by the player's estamina reality, then the chapter_chunks = category[chapter-1]
                #And then we might have maybe 200-500 chunks.
                #Without randomic sample, the choices always will be the same, and probabelly the most "efficient" groups of chunks will be chosen
                #The thing yet is the d_max and d_min definition values.
                #Another way of thinking is having a "d_max" and "d_min" based of the "dificuldade" AND the "d_ideal" again the "d_ideal = d_max - abs((i/qtd_chunks) * (d_max - d_min))" to offer a grow difficulty or tension
                #I really do not know. The problem, for me, is not the " d_ideal = d_max - abs((i/qtd_chunks) * (d_max - d_min))", but PRINCIPALLY the "d_max" and "d_min"  that should follow the vx_rex somehow, or the BigChunk will be way harder or even algoritmhcally impossible
                #" d_ideal = d_max - abs((i/qtd_chunks) * (d_max - d_min))" is a linear-crescent tension
                #"d_ideal = (d_max + d_min)/2" is a static distance 
                #The "punishement" ideia can be apllied in both of them.
                #If you takes too much distance, you will be apllied harder, the same if you be "experient player", the game will sticks punishing you (or the ghost, firstly)
                #I tend to stay with "d_ideal = d_max - abs((i/qtd_chunks) * (d_max - d_min))", but the "d_max = ?; d_min = ?; vx_rex = ???" is a "which parameter to use". We
                #can use "self.dificuldade", but self.dificuldade * "..."? 2000? 50000?
                #I need a game that follows the difficulty and the chapters selected hardness FinaLStamina samples in chunks_db, buut also that punishes dumb players,
                #and after, a randomicity in the last sample that can be based of the "punishement" by ther abs(d_rex-d_ideal) distance sqr²
                #The thing is: How this punishment will "force" a certain type of chunks slice?
                #Under the chapters, they are ordered by "t_total", the more time, the less easier
                #There are many things
                
                #I will suggest:
                    #d_max = X * vx_rex; d_min = Y * vx_rex
                    #d_ideal = d_max - abs((i/qtd_chunks) * (d_max - d_min))
                    #The "punishement" can be basicaly take a "less estaminaFinal" slices of chunks
                    #The thing, finally, is: A Hard Fun. Calibrated by "dificuldade" and "chapter" and random, we can use "punishment" as the abs(d_rex-d_ideal)^2 to put harder chunks
                    #However, this is not possible, because the game is run by the ghost, not interativelly. 
                    #So, the "error" is pre-computaded by the ghost. We ca use this in the algorithm, maybe. Because there is not an "error" thing.
    
        d_ideal = d_max - abs((i/qtd_chunks) * (d_max - d_min))
        
        if(estamina < 20):
            c = chunks_db["recovery"]
        elif(estamina > 80):
            c = chunks_db["drain"]
        else:
            c = chunks_db["neutral"]
        
        
        random_sample = random.sample(c[chapter-1], k = min(len(c[chapter-1]), 30))
                
        best_chunk, best_d_rex, best_estamina, best_is_tired = find_best_chunk(random_sample, d_rex, d_ideal, vx_rex, estamina, is_tired)
            
        if(best_chunk != None):
            print(f"Chunk {i} encontrada de {len(random_sample)} amostras com d_rex {abs(best_d_rex - d_ideal)} do d_ideal")
            i += 1
            d_rex = best_d_rex
            estamina = best_estamina
            is_tired = best_is_tired
            chunks.append(best_chunk["chunk"])
            history.append((estamina, d_rex, is_tired))
        else:
            print("NÃO FOI POSSÍVEL MANTER O REX LONGE! *obs: ampliar amostras para leitura OU, no pior dos casos, considere nerfar vx_rex!")
            chunks.pop()
            history.pop()
            estamina, d_rex, is_tired = history[-1]
            i -= 1
        
    end_algorithmn = time.time()
    t = end_algorithmn-start_algorithmn
    print(f"Tempo de algoritmo é {t}")
    return chunks