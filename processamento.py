from flask import request, session, select, redirect, url_for

def validar_livro(titulo_texto, autor_texto):
    if request.method == "POST":
        titulo_texto = request.form.get("titulo")
        autor_texto = request.form.get("autor")

        if titulo_texto and autor_texto:
            validar_livro = session.scalars(select(titulo_texto, autor_texto) where(titulo_texto=titulo_texto and autor_texto=autor_texto)).first()
        if not validar_livro:
            validar_livro = validar_livro(titulo_texto=titulo_texto, autor_texto=autor_texto)
            session.add(validar_livro)
            session.commit()

        return redirect(url_for("estante.html"))