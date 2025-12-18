from flask import Flask, request, render_template_string
import os
import re

app = Flask(__name__)


@app.route('/')
def index():
    ip = request.args.get('ip')
    salida_comando = ""

    if ip:
        # EL ERROR DE SEGURIDAD ESTÁ AQUÍ:
        # Concatenamos la entrada del usuario directamente al comando del sistema.
        comando = f"ping -c 2 {ip}"
        patron = r"^([0-9]{1,3}\.){3}[0-9]{1,3}$"
        comando_parseado = re.match(patron, ip)
        if comando_parseado:
            salida_comando = os.popen(comando).read()
        else:
            salida_comando = "ip invalida"

    return render_template_string("index.html", salida=salida_comando)

if __name__ == '__main__':
    # Corremos en el puerto 8080 de tu localhost (Termux)
    app.run(host='127.0.0.1', port=8080)
