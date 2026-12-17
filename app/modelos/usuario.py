from pydantic import BaseModel, ConfigDict, Field

class Usuario(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id_: int = Field(alias="id")
    nome: str
    email: str
    senha: str | None = None
    
class UsuarioCriarAtualizar(BaseModel):
    nome: str
    email: str
    senha: str | None = None