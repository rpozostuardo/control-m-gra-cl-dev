""" src/config/settings.py """
import os

def load_env_file(path):
    """Carga variables desde un archivo tipo /etc/default/BFACLGRA."""
    if not os.path.exists(path):
        print(f"⚠️ Archivo {path} no encontrado.")
        return
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, value = line.split("=", 1)
            os.environ[key] = value

# Cargar las variables desde /etc/default/BFACLGRA
load_env_file("/etc/default/BFACLGRA")

# Configuración de APIs
ENDPOINT_VAULT = os.getenv("ENDPOINT_VAULT")
PATH_VAULT_APIKEY_SGP = os.getenv("PATH_VAULT_APIKEY_SGP")
SGP_API_URL = os.getenv("SGP_API_URL")
ROLE_ID = os.getenv("ROLE_ID")
SECRET_ID = os.getenv("SECRET_ID")

# Configuración de Base de Datos Oracle
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_SERVICE_NAME = os.getenv("DB_SERVICE_NAME")