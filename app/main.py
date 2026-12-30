from fastapi import FastAPI 
from pydantic import BaseModel 

app = FastAPI(title="HelpDesk Lite")

class Chamado(BaseModel):
    titulo: str
    descricao: str 
    categoria: str  # rede, hardware, sofware, acesso
    prioridade: str # baixa, media, alta
    status: str = "aberto" # aberto, em andamento, finalizado 

chamados = [] 

@app.get("/")
def inicio():
    return {"mensagem": "HelpDesk Lite no ar!!!"}

@app.post("/chamados")
def criar_chamado(chamado: Chamado):
    chamados.append(chamado)
    return chamado 

@app.get("/chamados")
def lista_chamado():
    return chamados