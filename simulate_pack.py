def move_ghost(d, t_total, estamina, s_min, is_tired, in_mud=False, preserve=True, recharge=False):
    
    while d > 0:
        if(in_mud):
            if(preserve):
                d_max = (estamina / 5) * 100
                
                if(d_max >= d):
                    t_preserve = d / 100
                    estamina -= (t_preserve * 5)
                    t_total += t_preserve
                    d = 0
                    s_min = min(s_min, estamina)
                    #preserve = False
                    
                else:
                    t_walk = d_max / 100
                    t_total += t_walk
                    estamina = 0
                    s_min = 0
                    d -= d_max
                    is_tired = True
                    preserve = False
                    
            elif(not is_tired):
                d_max = (estamina / 20) * 200
                
                if(d_max >= d):
                    t_run = d / 200
                    estamina -= (t_run * 20)
                    t_total += t_run
                    d = 0
                    s_min= min(s_min, estamina)
                
                else:
                    t_run = d_max / 200
                    t_total += t_run
                    estamina = 0
                    s_min = 0
                    d -= d_max
                    is_tired = True
            
            elif is_tired and estamina > 0:
                d_max = (estamina / 5) * 100
                
                if(d_max >= d):
                    t_walk = d / 100
                    estamina -= (t_walk * 5)
                    t_total += t_walk
                    d = 0
                    s_min = min(s_min, estamina)
                else:
                    t_walk = d_max / 100
                    t_total += t_walk
                    estamina = 0
                    s_min = 0
                    d -= d_max
            else:
                t_crawl = d / 50
                t_total += t_crawl
                d = 0
                
        elif(recharge):
            t_recharge = d / 200
            t_total += t_recharge
            estamina = min(100, estamina + (t_recharge * 10))
            if(estamina >= 20):
                is_tired = False
            d = 0
                
        elif(is_tired):
            t_left = (20-estamina) / 10
            d_recuperation = t_left * 200
            d_walk = min(d_recuperation, d)
            
            t_walk = d_walk / 200
            t_total += t_walk
            estamina += t_walk * 10
            d -= d_walk
            
            if(estamina >= 20): is_tired = False
        
        else:
            d_max = (estamina / 20) * 400
        
            if d_max >= d:
                t_run = d / 400
                estamina -= (t_run * 20)
                t_total += t_run
                d = 0
                s_min = min(s_min, estamina)
            else:
                t_run = d_max / 400
                t_total += t_run
                estamina = 0
                s_min = 0
                d -= d_max
                is_tired = True
            
    return t_total, estamina, s_min, is_tired

def simulate_pack(estamina, s_min, is_tired, pack_id):
    
    pack_time = 0
    
    # --- MÓDULO 0: CHÃO VAZIO (500px) ---
    if pack_id == 0:
        pack_time, estamina, s_min, is_tired = move_ghost(500, pack_time, estamina, s_min, is_tired, False)
    
    # --- MÓDULO 1: UMA LAMA SIMPLES (500px) --- READY!
    #muds_coords.append((current_x + 170, 600)) 
    elif pack_id == 1:
        if(estamina >= 23.5):
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, False)
            estamina -= 20
            if(estamina <= 0):
                is_tired = True
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(75, pack_time, estamina, s_min, is_tired, False, False, False)
        elif(estamina >= 16.5):
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, True)
            estamina -= 20
            if(estamina <= 0):
                is_tired = True
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(75, pack_time, estamina, s_min, is_tired, False, False, False)
        else:
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, True)
            pack_time, estamina, s_min, is_tired = move_ghost(260, pack_time, estamina, s_min, is_tired, True, True, False)
            pack_time, estamina, s_min, is_tired = move_ghost(170, pack_time, estamina, s_min, is_tired, False, False, False)
        
    # --- MÓDULO 2: DUAS LAMAS CONSECUTIVAS COLADAS (500px) --- READY!
    #muds_coords.append((current_x + 180, 600))
    #muds_coords.append((current_x + 340, 600))
    elif pack_id == 2:
        #o ghost tem energia para correr à lama, pular, e correr até o fim in_mud
        if(estamina >= 30.5):
            pack_time, estamina, s_min, is_tired = move_ghost(80, pack_time, estamina, s_min, is_tired, False, False, False)
            estamina -= 20
            if(estamina <= 0):
                is_tired = True
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(65, pack_time, estamina, s_min, is_tired, True, False, False)
            #o ghost não tem energia para correr à lama, pular, e correr até o fim in_mud inicialmente, então faz recharge
        elif(estamina >= 22.5):
            pack_time, estamina, s_min, is_tired = move_ghost(80, pack_time, estamina, s_min, is_tired, False, False, True)
            estamina -= 20
            if(estamina <= 0):
                is_tired = True
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(65, pack_time, estamina, s_min, is_tired, True, True, False)
        #se não puder pular...recarregue e vá preservando
        else:
            pack_time, estamina, s_min, is_tired = move_ghost(80, pack_time, estamina, s_min, is_tired, False, False, True)
            pack_time, estamina, s_min, is_tired = move_ghost(420, pack_time, estamina, s_min, is_tired, True, True, False)
            
    # --- MÓDULO 3: LAMA + COOKIE AÉREO (500px) --- READY!
    #muds_coords.append((current_x + 170, 600))
    #cookies_coords.append((current_x + 224.5, 391)) 
    elif pack_id == 3:
        #ghost tem energia para correr e pular
        if(estamina >= 23.5):
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, False)
            estamina = min(100, estamina+30)
            pack_time += 0.888
            is_tired = False
            pack_time, estamina, s_min, is_tired = move_ghost(75, pack_time, estamina, s_min, is_tired, False, False, False)
        #ghost não tem energia para correr e pular, recarrega
        elif(estamina >= 16.5):
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, True)
            estamina = min(100, estamina + 30)
            pack_time += 0.888
            is_tired = False
            pack_time, estamina, s_min, is_tired = move_ghost(75, pack_time, estamina, s_min, is_tired, False, False, False)
        #priorizar guardar energia para não "crawlar" na lama
        else:
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, True)
            pack_time, estamina, s_min, is_tired = move_ghost(260, pack_time, estamina, s_min, is_tired, True, True, False)
            pack_time, estamina, s_min, is_tired = move_ghost(170, pack_time, estamina, s_min, is_tired, False, False, False)
            
    # --- MÓDULO 4: ÁGUA NO CHÃO (500px) --- READY!
    #waters_coords.append((current_x + 228.5, 535))
    elif pack_id == 4:
        pack_time, estamina, s_min, is_tired = move_ghost(128.5, pack_time, estamina, s_min, is_tired, False, False, False)
        estamina = min(100, estamina + 50) #Colisão AABB terreste
        is_tired = False
        pack_time, estamina, s_min, is_tired = move_ghost(371.5, pack_time, estamina, s_min, is_tired, False, False, False)
        
    # --- MÓDULO 5: ÁGUA AÉREA (500px) --- READY!
    #waters_coords.append((current_x + 228.5, 391))
    elif pack_id == 5:
        if(estamina >= 20):
            estamina = min(100, estamina + 30)
            is_tired = False
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(145, pack_time, estamina, s_min, is_tired, False, False, False)
        elif(estamina >= 12.75):
            pack_time, estamina, s_min, is_tired = move_ghost(145, pack_time, estamina, s_min, is_tired, False, False, True)
            estamina = min(100, estamina + 30)
            pack_time += 0.888
            is_tired = False
        else:
            pack_time, estamina, s_min, is_tired = move_ghost(500, pack_time, estamina, s_min, is_tired, False, False, False)
            
            
    # --- MÓDULO 6: ÁGUA AÉREA EM CIMA DA LAMA (500px) --- READY
    #waters_coords.append((current_x + 228.5, 391))
    #muds_coords.append((current_x + 170, 600))
    elif pack_id == 6:
        if(estamina >= 23.5):
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, False)
            estamina = min(100, estamina + 30)
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(75, pack_time, estamina, s_min, is_tired, False, False, False)
        elif(estamina >= 20):
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, True)
            estamina = min(100, estamina + 30)
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(75, pack_time, estamina, s_min, is_tired, False, False, False)
        else:
            pack_time, estamina, s_min, is_tired = move_ghost(70, pack_time, estamina, s_min, is_tired, False, False, True)
            pack_time, estamina, s_min, is_tired = move_ghost(260, pack_time, estamina, s_min, is_tired, True, True, False)
            pack_time, estamina, s_min, is_tired = move_ghost(170, pack_time, estamina, s_min, is_tired, False, False, False)
            
            
    # --- MÓDULO 7: ÁGUA AÉREA EM CIMA DE DUAS LAMAS (500px) --- READY
    #waters_coords.append((current_x + 318.5, 391))
    #muds_coords.append((current_x + 180, 600))
    #muds_coords.append((current_x + 340, 600))
    elif pack_id == 7:
        if(estamina >= 24):
            pack_time, estamina, s_min, is_tired = move_ghost(80, pack_time, estamina, s_min, is_tired, False, False, False)
            estamina = min(100, estamina + 30)
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(65, pack_time, estamina, s_min, is_tired, True, False, False)
        elif(estamina >= 20):
            pack_time, estamina, s_min, is_tired = move_ghost(80, pack_time, estamina, s_min, is_tired, False, False, True)
            estamina = min(100, estamina + 30)
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(65, pack_time, estamina, s_min, is_tired, True, False, False)
        else:
            pack_time, estamina, s_min, is_tired = move_ghost(80, pack_time, estamina, s_min, is_tired, False, False, True)
            pack_time, estamina, s_min, is_tired = move_ghost(420, pack_time, estamina, s_min, is_tired, True, True, False)
            

    # --- MÓDULO 8: ÁGUA IN_MUD ENTRE 2 LAMAS (500px) --- READY!
    #waters_coords.append((current_x + 318.5, 535))
    #muds_coords.append((current_x + 180, 600))
    #muds_coords.append((current_x + 340, 600))
    elif pack_id == 8:
        if(estamina >= 22.939):
            pack_time, estamina, s_min, is_tired = move_ghost(58.78, pack_time, estamina, s_min, is_tired, False, False, False)
            estamina = min(100, estamina + 30)
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(86.22, pack_time, estamina, s_min, is_tired, True, False, False)
        elif(estamina >= 17.061):
            pack_time, estamina, s_min, is_tired = move_ghost(58.78, pack_time, estamina, s_min, is_tired, False, False, True)
            estamina = min(100, estamina + 30)
            pack_time += 0.888
            pack_time, estamina, s_min, is_tired = move_ghost(86.22, pack_time, estamina, s_min, is_tired, True, False, False)
        else:
            pack_time, estamina, s_min, is_tired = move_ghost(80, pack_time, estamina, s_min, is_tired, False, False, True)
            pack_time, estamina, s_min, is_tired = move_ghost(420, pack_time, estamina, s_min, is_tired, True, True, False)
    
    return pack_time, estamina, s_min, is_tired