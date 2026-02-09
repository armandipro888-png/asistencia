from flask import Flask, render_template_string, request, redirect, session, send_file
import csv
import os
from openpyxl import Workbook

app = Flask(__name__)
app.secret_key = "clave_super_segura"

# Usuario y contraseña (puedes cambiar)
USUARIO = "profesor"
PASSWORD = "1234"

# ---------------- LOGIN ----------------

LOGIN_HTML = """
<h2>Login Profesor</h2>
<form method="POST">
Usuario: <input type="text" name="usuario"><br><br>
Contraseña: <input type="password" name="password"><br><br>
<input type="submit" value="Ingresar">
</form>
<p style="color:red;">{{error}}</p>
"""

@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        if request.form["usuario"] == USUARIO and request.form["password"] == PASSWORD:
            session["logged_in"] = True
            return redirect("/")
        else:
            error = "Credenciales incorrectas"
    return render_template_string(LOGIN_HTML, error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# ---------------- PANEL PRINCIPAL ----------------

HTML = """
<h1>Asistencia Estudiantil</h1>
<a href="/descargar">📥 Descargar Excel</a> |
<a href="/logout">Cerrar sesión</a>
<br><br>

<table border="1">
<tr>
<th>ID</th>
<th>Nombre</th>
<th>Fecha</th>
<th>Hora</th>
</tr>
{% for fila in datos %}
<tr>
<td>{{fila[0]}}</td>
<td>{{fila[1]}}</td>
<td>{{fila[2]}}</td>
<td>{{fila[3]}}</td>
</tr>
{% endfor %}
</table>
"""

@app.route("/")
def index():
    if not session.get("logged_in"):
        return redirect("/login")

    datos = []
    if os.path.exists("asistencia.csv"):
        with open("asistencia.csv", "r") as f:
            reader = csv.reader(f)
            datos = list(reader)

    return render_template_string(HTML, datos=datos)

# ---------------- DESCARGAR EXCEL ----------------

@app.route("/descargar")
def descargar():
    if not session.get("logged_in"):
        return redirect("/login")

    wb = Workbook()
    ws = wb.active
    ws.append(["ID", "Nombre", "Fecha", "Hora"])

    if os.path.exists("asistencia.csv"):
        with open("asistencia.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                ws.append(row)

    archivo_excel = "asistencia.xlsx"
    wb.save(archivo_excel)

    return send_file(archivo_excel, as_attachment=True)

# ---------------- INICIAR SERVIDOR ----------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
