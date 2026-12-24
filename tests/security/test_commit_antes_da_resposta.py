from fastapi.routing import APIRoute

from app.api.routes import admin, survey
from app.database.session import get_db


def _dependencias(dependant):
    for dep in dependant.dependencies:
        yield dep
        yield from _dependencias(dep)


def test_commit_acontece_antes_de_a_resposta_sair():
    rotas = [r for modulo in (admin, survey) for r in modulo.router.routes if isinstance(r, APIRoute)]
    sessoes = [(r.path, d.scope) for r in rotas for d in _dependencias(r.dependant) if d.call is get_db]
    assert sessoes
    assert [path for path, scope in sessoes if scope != "function"] == []
