from pydantic import BaseModel, ConfigDict, Field

class Cliente(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id_: int = Field(alias="id")
    nome: str
    email: str
    telefone: str

class ClienteCriarAtualizar(BaseModel):
    nome:str
    email:str
    telefone:str
