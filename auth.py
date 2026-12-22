from functools import wraps

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from sqlalchemy import select
from werkzeug.security import check_password_hash

from database import Sessao
from models import Usuario


auth_bp = Blueprint("auth", __name__)


def login_obrigatorio(funcao):
    """Redireciona para o login quando não há usuário na sessão."""

    @wraps(funcao)
    def envolvida(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Faça login para acessar sua estante.")
            return redirect(url_for("auth.login"))
        return funcao(*args, **kwargs)

    return envolvida


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        senha = request.form.get("senha", "")
        with Sessao() as sessao:
            usuario = sessao.scalars(
                select(Usuario).where(Usuario.email == email)
            ).first()

            if usuario and check_password_hash(usuario.senha, senha):
                session['user_id'] = usuario.id
                return redirect(url_for("auth.base"))
            else:
                return redirect(url_for("auth.login"))
            
            # TODO R4: substitua as duas linhas abaixo pela verificação do login
            # conforme o enunciado (check_password_hash, session, redirect/flash). Feito!!!
        return render_template("login.html")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    # TODO R4: remova os dados do usuário da sessão e redirecione para o login. Feito!!!
    
    session.pop('user.id', None)
    
    return redirect(url_for("auth.login"))
