"""Rotas da API do Algo Novo."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from ..services import mensagens

router = APIRouter(prefix="/api", tags=["api"])


class MensagemEntrada(BaseModel):
    """Corpo esperado no endpoint POST /api/mensagem."""

    nome: str = Field(min_length=1, max_length=80)
    texto: str = Field(min_length=1, max_length=500)


@router.get("/status")
def status():
    """
    Endpoint de teste da API.

    Método: GET
    Resposta (200):
        {"status": "ok", "mensagem": "Backend funcionando"}
    """
    return {"status": "ok", "mensagem": "Backend funcionando"}


@router.get("/saudacao/{nome}")
def saudacao(nome: str):
    """Devolve uma saudação simples usando o nome informado na URL."""
    if not nome.strip():
        raise HTTPException(status_code=400, detail="Informe um nome válido.")
    return {"saudacao": mensagens.criar_saudacao(nome)}


@router.post("/mensagem")
def receber_mensagem(dados: MensagemEntrada):
    """Recebe nome e texto, valida e confirma o recebimento."""
    return {
        "recebido": True,
        "resposta": mensagens.criar_resposta(dados.nome.strip(), dados.texto.strip()),
    }
