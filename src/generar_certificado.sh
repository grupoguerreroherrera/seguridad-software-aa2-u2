#!/usr/bin/env bash
# ============================================================
#  generar_certificado.sh
#  Genera una clave privada RSA y un certificado digital
#  auto-firmado X.509 para el Sistema de Reservas (HTTPS).
#
#  Taller Grupal AA2 - Unidad 2 - Seguridad en Software
#  Grupo Empresarial Guerrero Herrera (GEGH)
# ============================================================
set -e

KEY="reservas-lanieblabucaramanga.key"
CRT="reservas-lanieblabucaramanga.crt"
CNF="openssl-san.cnf"

echo "==> [1/3] Generando clave privada RSA de 2048 bits..."
openssl genrsa -out "$KEY" 2048
chmod 600 "$KEY"

echo "==> [2/3] Generando certificado auto-firmado X.509 (vigencia 365 dias)..."
openssl req -x509 -new -nodes \
  -key "$KEY" \
  -sha256 -days 365 \
  -out "$CRT" \
  -config "$CNF"

echo "==> [3/3] Verificando correspondencia clave <-> certificado..."
KEY_MOD=$(openssl rsa -in "$KEY" -modulus -noout | openssl md5)
CRT_MOD=$(openssl x509 -in "$CRT" -modulus -noout | openssl md5)

if [ "$KEY_MOD" = "$CRT_MOD" ]; then
  echo "    OK: el certificado corresponde a la clave privada."
else
  echo "    ERROR: la clave y el certificado NO coinciden."
  exit 1
fi

echo ""
echo "Listo. Archivos generados:"
echo "  - $KEY  (clave privada — NO subir a GitHub)"
echo "  - $CRT  (certificado publico)"
echo ""
echo "Inspeccionar el certificado:"
echo "  openssl x509 -in $CRT -text -noout"
