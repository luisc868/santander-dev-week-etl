import pandas as pd
import json
from fastapi import FastAPI


app = FastAPI(title="Santander ETL API")

# Dados simulados
api_simulada_usuarios = {
    1: {"id": 1, "nome": "Ana Silva", "conta": "1234-5", "news": []},
    2: {"id": 2, "nome": "Bruno Costa", "conta": "6789-0", "news": []},
    3: {"id": 3, "nome": "Carlos Souza", "conta": "5432-1", "news": []}
}

@app.post("/executar-pipeline")
def rodar_pipeline_etl():
    ids_usuarios = [1, 2, 3] 
    usuarios_finais = []
    
    # 1. EXTRACT
    for user_id in ids_usuarios:
        if user_id in api_simulada_usuarios:
            usuarios_finais.append(api_simulada_usuarios[user_id])

    # 2. TRANSFORM
    for usuario in usuarios_finais:
        nome = usuario["nome"]
        mensagem_marketing = f"Olá, {nome}! Invista no seu futuro hoje mesmo com as opções de CDB do Santander. Fale com seu gerente!"
        usuario["news"] = [{"message": mensagem_marketing}]

    # 3. LOAD
    with open("usuarios_com_marketing.json", "w", encoding="utf-8") as f:
        json.dump(usuarios_finais, f, indent=4, ensure_ascii=False)

    return {
        "status": "sucesso",
        "mensagem": "Pipeline de ETL executado via API!",
        "dados_processados": usuarios_finais
    }