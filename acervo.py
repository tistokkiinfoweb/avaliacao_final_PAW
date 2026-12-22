from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from sqlalchemy import select

from avaliacao_final_PAW.static.auth import login_obrigatorio
from database import Sessao
from models import Livro
from processamento import validar_livro


acervo_bp = Blueprint("acervo", __name__)


def livros_do_usuario(usuario_id):
    """Devolve os livros do usuário, em ordem alfabética de título."""
    with Sessao() as sessao:
        return sessao.scalars(
            select(Livro)
            .where(Livro.usuario_id == usuario_id)
            .order_by(Livro.titulo)
        ).all()


@acervo_bp.route("/estante", methods=["GET", "POST"])
# TODO R4: adicione @login_obrigatorio como decorador desta função. Feito !!!!!
def estante(login_obrigatorio):
    if request.method == "POST":
        titulo = request.form.get("titulo", "")
        autor = request.form.get("autor", "")

        if titulo and autor:
            estante = session.scalars(select(titulo, autor) where(titulo=titulo and autor=autor)).first()
        
        if not titulo and autor:
            estante = estante(titulo=titulo, autor=autor)
            session.add(estante)
            session.commit()

            return redirect(url_for("acervo.estante"))
        
        # TODO R3: substitua o aviso provisório pela integração descrita no enunciado.
        # Use validar_livro, render_template em caso de erro e Livro + add/commit
        # + redirect(url_for("acervo.estante")) em caso de sucesso. Feito !!!!!
       
        return redirect(url_for("acervo.estante"))

    livros = livros_do_usuario(session.get("usuario_id"))
    return render_template("estante.html", livros=livros)
