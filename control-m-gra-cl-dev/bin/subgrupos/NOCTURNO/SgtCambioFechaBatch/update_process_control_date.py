import os
from datetime import datetime
from database.connection_db import connect_to_database
from database.process_control_date.process_control_date import get_process_control_date, update_process_control_date
from utils.logger import get_logger
from utils.sgp_dates import get_sgp_dates

FECHAHORA = datetime.now().strftime('%Y%m%d%H%M%S')
REF_LOG = os.environ.get("REF_LOG")
logger = get_logger(f"{REF_LOG}/GarSgtCambioFechaBatch.{FECHAHORA}")

def main():
    logger.info("Inicio de SgtCambioFechaBatch.py")

    try:
        logger.info("Conectando a la base de datos Garantías OCI...")
        with connect_to_database(logger=logger) as connection:
            logger.info("Conexión a BD establecida correctamente")

            logger.info("Obteniendo fechas desde SGP...")
            sgp_dates = get_sgp_dates()
            logger.info(f"Fechas obtenidas desde SGP: {sgp_dates}")

            # --- Parseo de fecha SGP con año completo (YYYY) ---
            process_date_sgp_str = sgp_dates.get("businessDates", {}).get("processDate")
            process_date_sgp = datetime.strptime(process_date_sgp_str, "%Y-%m-%dT%H:%M:%S").date()  # datetime completo

            logger.info(f"Fecha SGP: {process_date_sgp}")

            # Creación de cursor
            cursor = connection.cursor()

            logger.info("Obteniendo fecha de control (desde control_process)...")
            process_control_dates = get_process_control_date(logger, cursor)

            # --- Parseo de fecha de control desde DB ---
            process_date_pc_str = process_control_dates.get("process_date")
            process_date_pc = datetime.strptime(process_date_pc_str, "%d/%m/%Y").date()  # datetime completo

            logger.info(f"Fechas obtenidas - PROCESS_DATE: {process_date_pc}")

            # Comparación
            if process_date_sgp == process_date_pc:
                logger.info(f"Fecha {process_date_pc.strftime('%d/%m/%Y')} ya se encontraba actualizada, se aborta ejecución del proceso")
                return 1

            logger.info("Actualizando fecha de control...")
            # --- Pasar cursor y datetime completo, no solo date ---
            update_process_control_date(logger, cursor, process_date_sgp)
            connection.commit()  # commit sobre la conexión, no el cursor

            logger.info("Fecha actualizada en PROCESS_CONTROL")

    except Exception as e:
        logger.error(f"Fallo general en el proceso: {e}", exc_info=True)
    finally:
        logger.info("Fin de SgtCambioFechaBatch.py")


if __name__ == "__main__":
    main()