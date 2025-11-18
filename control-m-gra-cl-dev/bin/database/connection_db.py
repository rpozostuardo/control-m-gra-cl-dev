""" Script que carga variables de entorno y se conecta a la base de datos """

import os
import oracledb
import textwrap
from config.settings import DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_SERVICE_NAME

oracledb.init_oracle_client()

def connect_to_database(logger):
    """Establece y retorna la conexión a la base de datos especificada"""
    try:
        # Validar que las variables de entorno estén definidas
        if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_SERVICE_NAME]):
            raise ValueError("Faltan variables de configuración de base de datos en el entorno del servidor")

        # Construir el DSN (Data Source Name) con los parámetros de conexión
        # dsn = f"""(DESCRIPTION=
        #     (CONNECT_TIMEOUT=5)
        #     (TRANSPORT_CONNECT_TIMEOUT=3)
        #     (RETRY_COUNT=3)
        #     (ADDRESS_LIST=
        #         (LOAD_BALANCE=on)
        #         (ADDRESS=(PROTOCOL=TCP)(HOST={DB_HOST})(PORT={DB_PORT}))
        #     )
        #     (CONNECT_DATA=(SERVICE_NAME={DB_SERVICE_NAME}))
        # )"""

        logger.info(f"Intentando conectar a la base de datos {DB_SERVICE_NAME} con usuario {DB_USER}")

        return oracledb.connect(
            user=DB_USER,
            password=DB_PASSWORD,
            host=DB_HOST,
            port=DB_PORT,
            service_name=DB_SERVICE_NAME,
            # dsn=dsn
        )

    except oracledb.DatabaseError as e:
        error_obj, *_ = e.args
        detalle_error = textwrap.dedent(f"""
        Error al conectar a la base de datos.
        Código de error: {error_obj.full_code}
        Mensaje del error: {error_obj.message}
        """)
        logger.error(detalle_error, exc_info=True)
        raise
    except ValueError as e:
        logger.error(f"Error de configuración: {e}", exc_info=True)
        raise
