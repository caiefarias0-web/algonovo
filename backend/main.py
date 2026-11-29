"""Algo Novo — aplicação FastAPI."""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pathlib import Path

from .routes import api

app = FastAPI(
    title="Algo Novo API",
    description="Backend de estudo para desenvolvimento web com Python.",
    version="0.1.0",
)

# CORS restrito: apenas as origens locais usadas no desenvolvimento.
# Não é necessário credenciais (cookies/autenticação) neste projeto.
_ORIGENS_PERMITIDAS = [
    "http://127.0.0.1:8000",
    "http://localhost:8000",
    "http://localhost:5500",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=_ORIGENS_PERMITIDAS,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# Políticas de resposta aplicadas a todas as rotas do projeto.
_HEADERS_SEGURANCA = {
    "Content-Security-Policy": (
        "default-src 'self'; "
        "base-uri 'self'; "
        "object-src 'none'; "
        "frame-ancestors 'none'; "
        "form-action 'self'; "
        "script-src 'self'; "
        "style-src 'self' 'unsafe-inline'; "
        "img-src 'self' data:; "
        "font-src 'self'; "
        "connect-src 'self'; "
        "upgrade-insecure-requests"
    ),
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=()",
}


@app.middleware("http")
async def aplicar_cabecalhos_seguranca(request: Request, call_next):
    """Adiciona os cabeçalhos de segurança e trata erros não previstos."""
    try:
        resposta = await call_next(request)
    except Exception:
        # Não devolve detalhes internos da exceção ao cliente.
        resposta = JSONResponse(
            status_code=500,
            content={"detail": "Erro interno do servidor."},
        )
    for cabecalho, valor in _HEADERS_SEGURANCA.items():
        resposta.headers[cabecalho] = valor
    return resposta


app.include_router(api.router)

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


@app.get("/", include_in_schema=False)
def pagina_inicial():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/sobre.html", include_in_schema=False)
def pagina_sobre():
    return FileResponse(FRONTEND_DIR / "sobre.html")


@app.get("/robots.txt", include_in_schema=False)
def robots():
    return FileResponse(FRONTEND_DIR / "robots.txt", media_type="text/plain")


@app.get("/sitemap.xml", include_in_schema=False)
def sitemap():
    return FileResponse(FRONTEND_DIR / "sitemap.xml", media_type="application/xml")


app.mount("/css", StaticFiles(directory=FRONTEND_DIR / "css"), name="css")
app.mount("/js", StaticFiles(directory=FRONTEND_DIR / "js"), name="js")
app.mount("/assets", StaticFiles(directory=FRONTEND_DIR / "assets"), name="assets")
