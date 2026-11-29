"""Rotas da API do Algo Novo."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..services import mensagens

router = APIRouter(prefix="/api", tags=["api"])


class MensagemEntrada(BaseModel):
    nome: str
    texto: str


@router.get("/status")
def status():
    return {"status": "ok", "mensagem": "Backend funcionando"}


@router.get("/saudacao/{nome}")
def saudacao(nome: str):
    if not nome.strip():
        raise HTTPException(status_code=400, detail="Informe um nome válido.")
    return {"saudacao": mensagens.criar_saudacao(nome)}


@router.post("/mensagem")
def receber_mensagem(dados: MensagemEntrada):
    if not dados.nome.strip() or not dados.texto.strip():
        raise HTTPException(status_code=400, detail="Nome e texto são obrigatórios.")

    return {
        "recebido": True,
        "resposta": mensagens.criar_resposta(dados.nome, dados.texto),
    }
