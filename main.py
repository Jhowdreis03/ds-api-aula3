#importnado FastAPI
from fastapi import FastAPI

#Criando um titulo
app = FastAPI(title="Minha Primeira API")

#Banco de dados na memória
alunos = [
    {"id": 1, "nome": "Jhonathan Reis", "telefone": "11999999999"}
]

#rota home
@app.get("/")
def home():
    return {"mensagem": "API rodando com sucesso"}

#rota alunos
@app.get("/alunos")
def listar_alunos():
    return alunos