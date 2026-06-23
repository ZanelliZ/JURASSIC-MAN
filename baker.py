import itertools
import json
from simulate_pack import simulate_pack

def gerar_todas_as_chunks():
    print("Assando as fases...")
    packs_disponiveis = list(range(9)) # [0, 1, 2 ... 14]
    todas_permutacoes = list(itertools.product(packs_disponiveis, repeat=4))
    
    chunks_db = {
        "drain": [[], [], []],
        "neutral": [[], [], []],
        "recovery": [[], [], []]
    }
    
    standards = {
        "drain": {
            "S0": 80, 
            0: lambda sf: 0 <= sf <= 20, 
            # Drain foca na queda (sm)
            1: lambda sf: 13 < sf <= 20, 
            2: lambda sf: 6 < sf <= 13,
            3: lambda sf: 0 <= sf <= 6
            },
            
        "neutral": {
            "S0": 50, 
            0: lambda sf: 20 < sf <= 80, 
            # Neutral foca na recuperação (sf), e a bacia de captação final é o sf baixo
            1: lambda sf: 60 < sf <= 80, 
            2: lambda sf: 40 < sf <= 60, 
            3: lambda sf: 0 <= sf <= 40
            },
        "recovery": {
            "S0": 20, 
            0: lambda sf: 80 < sf <= 100,
            # Recovery obrigatoriamente foca na glória final (sf)
            1: lambda sf: 93 < sf <= 100, 
            2: lambda sf: 86 < sf <= 93, 
            3: lambda sf: 80 < sf <= 86
            }
        }
        
    for index, chunk in enumerate(todas_permutacoes):
        for category in standards.keys():
    
            S0 = standards[category]["S0"]
            category_rule = standards[category][0]
            ch1_rule = standards[category][1]
            ch2_rule = standards[category][2]
            ch3_rule = standards[category][3]
            
            t_total_chunk = 0
            s_final_chunk = S0
            s_min_chunk = S0
            is_tired = False
            
            for pack_id in chunk:
                t_pack, s_final_chunk, s_min_chunk, is_tired = simulate_pack(s_final_chunk, s_min_chunk, is_tired, pack_id)
                t_total_chunk += t_pack
                
            if category_rule(s_final_chunk):
                if ch1_rule(s_final_chunk):
                    chunks_db[category][0].append({"chunk": chunk, "t_total": t_total_chunk})
                elif ch2_rule(s_final_chunk):
                    chunks_db[category][1].append({"chunk": chunk, "t_total": t_total_chunk})
                elif ch3_rule(s_final_chunk):
                    chunks_db[category][2].append({"chunk": chunk, "t_total": t_total_chunk})
                
    for category in chunks_db.keys():
        for chapter in range(3):
            chunks_db[category][chapter].sort(key=lambda x: x["t_total"])
            
    return chunks_db

# 2. A MÁGICA DO JSON: Cria e Salva o Arquivo!
if __name__ == "__main__":
    db_final = gerar_todas_as_chunks()
    
    # Abre (ou cria) um arquivo chamado 'database_fases.json' e escreve os dados nele
    with open("database_fases.json", "w") as arquivo:
        json.dump(db_final, arquivo, indent=4)
        
    print("Database JSON gerado com sucesso!")