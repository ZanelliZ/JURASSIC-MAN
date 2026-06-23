def build_chunk(chunk, offset_x):
    muds_coords = []
    waters_coords = []
    cookies_coords = []
    
    current_x = offset_x
    
    for pack_id in chunk:
        
        # --- MÓDULO 0: CHÃO VAZIO (500px) --- READY!
        if pack_id == 0:
            current_x += 500
            
        # --- MÓDULO 1: UMA LAMA SIMPLES (500px) --- READY!
        elif pack_id == 1:
            muds_coords.append((current_x + 170, 600)) 
            current_x += 500
            
        # --- MÓDULO 2: DUAS LAMAS COLADAS (500px) --- READY
        elif pack_id == 2:
            muds_coords.append((current_x + 180, 600))
            muds_coords.append((current_x + 340, 600))
            current_x += 500
            
        # --- MÓDULO 3: LAMA + COOKIE AÉREO (500px) --- READY!
        elif pack_id == 3:
            muds_coords.append((current_x + 170, 600))
            cookies_coords.append((current_x + 224.5, 391)) 
            current_x += 500
        
        # --- MÓDULO 4: ÁGUA NO CHÃO (500px) --- READY!
        elif pack_id == 4:
            waters_coords.append((current_x + 228.5, 535))
            current_x += 500
        
        # --- MÓDULO 5: ÁGUA AÉREA (500px) --- READY!
        elif pack_id == 5:
            waters_coords.append((current_x + 228.5, 391))
            current_x += 500
            
        # --- MÓDULO 6: ÁGUA AÉREA EM CIMA DA LAMA (500px) --- READY!
        elif pack_id == 6:
            waters_coords.append((current_x + 228.5, 391))
            muds_coords.append((current_x + 170, 600))
            current_x += 500
            
        # --- MÓDULO 7: ÁGUA AÉREA EM CIMA DE DUAS LAMAS (500px) --- READY
        elif pack_id == 7:
            waters_coords.append((current_x + 318.5, 391))
            muds_coords.append((current_x + 180, 600))
            muds_coords.append((current_x + 340, 600))
            current_x += 500
            
        # --- MÓDULO 8: ÁGUA IN_MUD ENTRE 2 LAMAS (500px) ---
        elif pack_id == 8:
            waters_coords.append((current_x + 318.5, 535))
            muds_coords.append((current_x + 180, 600))
            muds_coords.append((current_x + 340, 600))
            current_x += 500
            
        
        '''# --- MÓDULO 9: ÁGUA IN_MUD ENTRE 2 LAMAS E COOKIE AÉREO (1000px) ---
        elif pack_id == 9:
            muds_coords.append((current_x + 200, 600))
            waters_coords.append((current_x + 360, 565))
            muds_coords.append((current_x + 555, 600))
            muds_coords.append((current_x + 715, 600))
            cookies_coords.append((current_x + 715, 391))
            current_x += 1000'''
            
    return muds_coords, waters_coords, cookies_coords