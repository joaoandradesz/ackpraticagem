"""Acesso ao Omie da ACK pelo helper local omie-ack/omie.py (a chave fica lá, fora deste repositório)."""
import importlib.util
from pathlib import Path

_p = Path(__file__).resolve().parents[2] / "omie-ack" / "omie.py"
_s = importlib.util.spec_from_file_location("omie_ack", _p)
_ack = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_ack)

call = _ack.call


def paginas(ep, metodo, chave_lista, base=None, por_pagina=100, pag="nPagina", rpp="nRegPorPagina", tot="nTotPaginas"):
    return _ack.pages(ep, metodo, base or {}, chave_lista, rpp=por_pagina, pag=pag, rpag=rpp, tp=tot)
