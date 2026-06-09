# -*- coding: utf-8 -*-
"""
Sistema de Reservas — Restaurante La Niebla (Bucaramanga)
Aplicacion web de demostracion servida sobre HTTPS con un certificado
digital auto-firmado generado con OpenSSL.

Taller Grupal AA2 - Unidad 2 - Seguridad en Software
Juan Felipe Guerrero Uruena | Angelica Saraith Herrera Osorio
"""
from flask import Flask, request, render_template_string
import ssl
import datetime

app = Flask(__name__)

PAGINA = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Reservas · Restaurante La Niebla</title>
  <style>
    body { font-family: 'Segoe UI', Arial, sans-serif; background:#0b0b0e; color:#f0f0f2;
           margin:0; padding:0; }
    .wrap { max-width:520px; margin:40px auto; padding:32px; background:#18181e;
            border-radius:16px; border:1px solid #c79e45; }
    h1 { color:#c79e45; font-size:24px; margin:0 0 4px; }
    .sub { color:#999; font-size:14px; margin-bottom:24px; }
    .secure { display:inline-block; background:rgba(69,180,140,.15); color:#45b48c;
              padding:6px 12px; border-radius:8px; font-size:13px; margin-bottom:20px; }
    label { display:block; margin:14px 0 4px; font-size:14px; color:#ccc; }
    input, select { width:100%; padding:10px; border-radius:8px; border:1px solid #333;
                    background:#0b0b0e; color:#f0f0f2; box-sizing:border-box; }
    button { margin-top:22px; width:100%; padding:12px; background:#c79e45; color:#0b0b0e;
             border:none; border-radius:8px; font-weight:bold; font-size:15px; cursor:pointer; }
    .ok { background:rgba(69,180,140,.15); color:#45b48c; padding:16px; border-radius:8px;
          margin-top:20px; font-size:14px; }
    .foot { text-align:center; color:#666; font-size:12px; margin-top:24px; }
  </style>
</head>
<body>
  <div class="wrap">
    <h1>Restaurante La Niebla</h1>
    <div class="sub">Sistema de reservas en línea · Bucaramanga</div>
    <div class="secure">🔒 Conexión segura (HTTPS) — certificado TLS activo</div>
    {% if not enviado %}
    <form method="POST">
      <label>Nombre del cliente</label>
      <input name="nombre" required>
      <label>Fecha de la reserva</label>
      <input name="fecha" type="date" required>
      <label>Número de personas</label>
      <select name="personas">
        <option>2</option><option>4</option><option>6</option><option>8</option>
      </select>
      <button type="submit">Confirmar reserva</button>
    </form>
    {% else %}
    <div class="ok">
      ✓ Reserva confirmada para <b>{{ nombre }}</b><br>
      Fecha: {{ fecha }} · Personas: {{ personas }}<br>
      Los datos viajaron cifrados mediante TLS.
    </div>
    {% endif %}
    <div class="foot">Conexión protegida con certificado digital X.509 · OpenSSL</div>
  </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def reservas():
    if request.method == "POST":
        return render_template_string(PAGINA, enviado=True,
            nombre=request.form.get("nombre"),
            fecha=request.form.get("fecha"),
            personas=request.form.get("personas"))
    return render_template_string(PAGINA, enviado=False)

if __name__ == "__main__":
    # Contexto SSL/TLS usando el certificado auto-firmado y su clave privada
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(
        certfile="reservas-lanieblabucaramanga.crt",
        keyfile="reservas-lanieblabucaramanga.key")
    print("Servidor HTTPS iniciado en https://localhost:8443")
    app.run(host="127.0.0.1", port=8443, ssl_context=context, debug=False)
