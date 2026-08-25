from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
 
app = FastAPI(title="API ETEC - Gestão Escolar")
 
# 1. SCHEMA DE VALIDAÇÃO (Pydantic)
# Define o contrato de dados: o que o cliente DEVE enviar no Body
class ProfessorSchema(BaseModel):
    nome: str
    disciplina: str
    email: str
 
# 2. BANCO DE DADOS EM MEMÓRIA (Lista temporária)
banco_professores = [
    {"id": 1, "nome": "Carlos Silva", "disciplina": "Desenvolvimento de Sistemas", "email": "carlos@etec.sp.gov.br"}
]
 
# Rota Raiz (Health Check)
@app.get("/")
def home():
    return {"mensagem": "API ETEC rodando com sucesso!"}
 
# ---------------------------------------------------------
# ROTAS DO CRUD DA ENTIDADE: PROFESSORES
# ---------------------------------------------------------
 
# READ (Listar todos + Query Parameter de Filtro Opcional)
@app.get("/professores", status_code=status.HTTP_200_OK)
def listar_professores(nome: str = None):
    # Se o cliente enviou um filtro (?nome=Carlos)
    if nome:
        resultado = [p for p in banco_professores if nome.lower() in p["nome"].lower()]
        return resultado
    return banco_professores
 
# READ (Buscar por Path Parameter / ID)
@app.get("/professores/{professor_id}", status_code=status.HTTP_200_OK)
def buscar_professor_por_id(professor_id: int):
    for professor in banco_professores:
        if professor["id"] == professor_id:
            return professor
    # Se não encontrou na lista, dispara exceção 404
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="Professor não encontrado no sistema"
    )
 
# CREATE (Cadastrar novo validando com Pydantic)
@app.post("/professores", status_code=status.HTTP_201_CREATED)
def criar_professor(dados_professor: ProfessorSchema):
    # Gera novo ID simples baseado no tamanho da lista
    novo_id = len(banco_professores) + 1
    # Converte o Pydantic em dicionário e adiciona o ID
    novo_registro = {"id": novo_id, **dados_professor.model_dump()}
    banco_professores.append(novo_registro)
    return novo_registro
 
# DELETE (Remover por ID)
@app.delete("/professores/{professor_id}", status_code=status.HTTP_200_OK)
def deletar_professor(professor_id: int):
    for index, professor in enumerate(banco_professores):
        if professor["id"] == professor_id:
            banco_professores.pop(index)
            return {"mensagem": f"Professor ID {professor_id} removido com sucesso!"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="Professor não encontrado no sistema"
    )