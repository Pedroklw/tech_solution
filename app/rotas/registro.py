from typing import Annotated

from fastapi import APIRouter, Depends, Form
from fastapi.requests import Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.banco_de_dados.usuario_repositorio import UsuarioRepositorio
from app.dependencias import obter_usuario_repositorio
from app.modelos.usuario import UsuarioCriarAtualizar


router = APIRouter(
    prefix="/registro"
)

templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
async def pagina_registro(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="registro.html",
        context={},
    )


@router.post("/", response_class=HTMLResponse)
async def registrar_usuario(
    usuario_repositorio: Annotated[UsuarioRepositorio, Depends(obter_usuario_repositorio)],
    request: Request,
    nome: str = Form(...),
    email: str = Form(...),
    senha: str = Form(...),
    confirma_senha: str = Form(...),
):
    data = {
        "nome": nome,
        "email": email,
        "senha": senha,
        "confirma_senha": confirma_senha,
    }

    if not all([email, senha, nome, confirma_senha]):
        return templates.TemplateResponse(
            request=request,
            name="registro.html",
            context={"error": "Campos obrigatórios faltantes", **data},
            status_code=400,
        )

    if senha != confirma_senha:
        return templates.TemplateResponse(
            request=request,
            name="registro.html",
            context={"error": "As senhas não coincidem", **data},
            status_code=400,
        )

    usuario_existente = await usuario_repositorio.buscar_usuario_por_email(email)
    if usuario_existente:
        return templates.TemplateResponse(
            request=request,
            name="registro.html",
            context={"error": "Email já cadastrado", **data},
            status_code=400,
        )

    usuario_criar = UsuarioCriarAtualizar(nome=nome, email=email, senha=senha)
    usuario = await usuario_repositorio.criar_usuario(usuario_criar)
    if usuario:
        return RedirectResponse(url="/login/", status_code=303)

    return templates.TemplateResponse(
        request=request,
        name="registro.html",
        context={"error": "Não foi possível criar o usuário. Tente novamente.", **data},
        status_code=500,
    )