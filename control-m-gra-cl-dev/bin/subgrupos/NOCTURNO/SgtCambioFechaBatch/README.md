# SgtCambioFechaBatch

## Descripción

Proceso batch nocturno que sincroniza la fecha de proceso (`PROCESS_DATE`) de la tabla `PROCESS_CONTROL` con la fecha obtenida desde el servicio SGP.

**Flujo**:
1. Obtiene fecha actual desde API SGP (vía Vault)
2. Consulta fecha en tabla `PROCESS_CONTROL`
3. Si son diferentes → actualiza la fecha | Si son iguales → aborta

---

## Configuración

### Variables de Entorno Requeridas

```bash
# Conexión a Base de Datos
CORPASSWD_GAR
REF_LOG

# Credenciales Vault
ROLE_ID
SECRET_ID

# Oracle Client (opcional, tiene valor por defecto)
TNS_ADMIN="/u01/home/app/oracle/oracle/product/19.0.0/client/network/admin"
```

### Archivo .env

Crear `bin/config/.env`:

```bash
ENDPOINT_VAULT="https://vault-core-qa.fif.tech/v1/auth/approle/login"
VAULT_SECRET_PATH="https://vault-core-qa.fif.tech/v1/secret/data/path/to/secret"
SGP_API_URL="https://api-sgp.fif.tech/v1/parameters/dates"
```

---

## Ejecución

### Opción 1: Ejecución Directa

# Ejecutar
cd ${MAILQUE}/subgrupos/NOCTURNO/SgtCambioFechaBatch
python3 SgtCambioFechaBatch.py
```

---

## Logs

**Ubicación**: `$REF_LOG/GarSgtCambioFechaBatch.YYYYMMDDHHMMSS.log`

**Ejemplo**: `/u01/home/apli/BFACLGRA/logs/GarSgtCambioFechaBatch.20251007162550.log`

---

## Códigos de Salida

- **0**: Fecha actualizada exitosamente
- **1**: Fecha ya estaba actualizada (sin cambios)
- **Otro**: Error en la ejecución

