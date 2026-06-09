# 🔐 Implementación de Certificados Digitales en una Aplicación Web

> **Taller Grupal — AA2 · Unidad 2 (Cifrado y Autenticación)**
> Asignatura: **Seguridad en Software** · Ingeniería de Software
> Tecnológica del Oriente — Bucaramanga, Colombia

Generación de un **certificado digital auto-firmado** con OpenSSL y su
implementación sobre **HTTPS/TLS** en una aplicación web de demostración:
el *Sistema de Reservas* del Restaurante La Niebla.

---

## 👥 Integrantes

| Integrante | Programa |
|---|---|
| **Juan Felipe Guerrero Urueña** | Ingeniería de Software — 7.º semestre |
| **Angélica Saraith Herrera Osorio** | Ingeniería de Software — 7.º semestre |

**Docente:** Helio Ruber López Carreño

---

## 🎯 Objetivo

Comprender, de forma práctica, cómo un certificado digital protege la
comunicación entre un cliente y un servidor web. El taller cubre el ciclo
completo: generación de la clave privada, emisión del certificado
auto-firmado, su implementación en el servidor y la verificación de la
conexión cifrada.

---

## 🗂️ Estructura del repositorio

```
.
├── src/
│   ├── app_reservas.py            # App web (Flask) servida sobre HTTPS
│   ├── openssl-san.cnf            # Configuración del certificado (SAN, extensiones)
│   └── generar_certificado.sh     # Script que automatiza la generación
├── evidencias/
│   ├── reservas-...-.crt          # Certificado público X.509 (seguro de publicar)
│   ├── 03_inspeccion_certificado.txt
│   ├── 06_prueba_tls.txt          # Handshake TLS 1.3 real capturado
│   ├── 07_pagina_get.png          # Captura de la app sobre HTTPS
│   └── 08_pagina_confirmada.png
├── docs/
│   └── informe.pdf                # Informe académico completo (PDF)
├── requirements.txt               # Dependencias del proyecto
├── LICENSE                        # Licencia MIT
├── .gitignore
└── README.md
```

---

## 🔑 Procedimiento

### 1. Generar la clave privada (RSA 2048 bits)
```bash
openssl genrsa -out reservas-lanieblabucaramanga.key 2048
```

### 2. Emitir el certificado auto-firmado (X.509, vigencia 1 año)
```bash
openssl req -x509 -new -nodes \
  -key reservas-lanieblabucaramanga.key \
  -sha256 -days 365 \
  -out reservas-lanieblabucaramanga.crt \
  -config openssl-san.cnf
```

### 3. Verificar el certificado
```bash
openssl x509 -in reservas-lanieblabucaramanga.crt -text -noout
```

### 4. Levantar la aplicación web sobre HTTPS
```bash
pip install -r requirements.txt
python3 src/app_reservas.py
# Disponible en https://localhost:8443
```

> O bien, ejecutar todo el proceso de una vez:
> ```bash
> cd src && bash generar_certificado.sh
> ```

---

## 🔬 Resultado de la conexión TLS

La prueba real contra el servidor confirma el cifrado activo:

| Parámetro | Valor |
|---|---|
| Protocolo | **TLS 1.3** |
| Suite de cifrado | **TLS_AES_256_GCM_SHA384** (256 bits) |
| Subject == Issuer | ✓ (confirma **auto-firmado**) |
| Respuesta | **HTTP/1.1 200 OK** sobre canal cifrado |

---

## ⚠️ Nota de seguridad

La **clave privada (`.key`) nunca se incluye en este repositorio**. Está
excluida mediante `.gitignore`, ya que es el secreto que respalda todo el
certificado: publicarla comprometería la seguridad del sistema. En el
repositorio solo se versiona el **certificado público (`.crt`)**, que por
diseño está pensado para distribuirse.

---

## 🛠️ Tecnologías

`OpenSSL 3.0` · `Python 3.12` · `Flask` · `TLS 1.3` · `X.509`

---

## 📄 Licencia

Este proyecto se distribuye bajo la licencia **MIT**. Consulta el archivo [LICENSE](LICENSE) para más detalles.

---

<sub>Grupo Empresarial Guerrero Herrera (GEGH) · grupoguerreroherrera.com</sub>
