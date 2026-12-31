"""Modelo local. A identidade já foi verificada no cenário fictício."""


def consultar(usuario, empresa, contato_id, *, vinculos, fichas):
    if (usuario, empresa) not in vinculos:
        return 403, None
    chave = (empresa, contato_id)
    if chave not in fichas:
        return 404, None
    return 200, dict(fichas[chave])
