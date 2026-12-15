from  fastapi import APIRouter
from app.modelos.cliente import Cliente

router = APIRouter(
    prefix="/clientes",
)

CLIENTE_LIST = clientes_list = [
        Cliente(id_=1 ,nome="Pedro", email="Pedro@gmail.com", telefone="9313284219"),
        Cliente(id_=2, nome="João", email="joao@gmail.com", telefone="9393784219")
        ]

@router.get("/",response_model=list[Cliente])
async def listar_clientes():
    return CLIENTE_LIST

@router.get("/{cliente_id}", response_model=Cliente | None)
async def obter_cliente(cliente_id: int):
    for cliente in CLIENTE_LIST:
        if cliente.id_ == cliente_id:
            return cliente
    return None