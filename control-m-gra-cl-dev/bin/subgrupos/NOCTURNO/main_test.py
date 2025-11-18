''' IMPORTACIÓN DE MÓDULO DESDE UN DIRECTORIO DIFERENTE '''
from config.settings import ENDPOINT_VAULT, VAULT_SECRET_PATH, SGP_API_URL, VAR_TEST
from database.connection_db import connect_to_database
from utils.logger import get_logger

logger = get_logger("NOCTURNO")

logger.info(f"ENDPOINT_VAULT: {ENDPOINT_VAULT}")
logger.info(f"VAULT_SECRET_PATH: {VAULT_SECRET_PATH}")
logger.info(f"SGP_API_URL: {SGP_API_URL}")
logger.info(f"VAR_TEST: {VAR_TEST}")

def main():
    logger.info("Inicio del proceso batch NOCTURNO")
    try:
        logger.info("Procesando datos...")
        with connect_to_database(logger=logger) as connection:
            logger.info("Conexión a BD establecida correctamente")
            # aquí iría la lógica con la BD
    except Exception as e:
        logger.error(f"Fallo general en el proceso: {e}", exc_info=True)
    finally:
        logger.info("Fin del proceso")

if __name__ == "__main__":
    main()