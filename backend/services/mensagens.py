"""
Algo Novo — lógica de negócio (services).

RESPONSABILIDADE DESTE ARQUIVO:
    Conter funções que fazem o "trabalho" da aplicação, separadas das rotas.

POR QUE SEPARAR?
    Assim a rota fica enxuta: ela só recebe e responde. Se você quiser mudar
    como a saudação é montada, edita apenas aqui, sem mexer nas rotas.
"""


def criar_saudacao(nome: str) -> str:
    """Monta uma saudação simples a partir do nome recebido."""
    return f"Olá, {nome}! Bem-vindo ao Algo Novo."


def criar_resposta(nome: str, texto: str) -> str:
    """Monta a resposta confirmando a mensagem enviada pelo frontend."""
    return f"{nome} disse: {texto}"
