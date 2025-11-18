import os
from datetime import datetime
from database.connection_db import connect_to_database
from database.process_control_date.process_control_date import get_process_control_date
from database.accounting_movements.monthly_movements import get_monthly_movements
from utils.logger import get_logger

FECHAHORA = datetime.now().strftime('%Y%m%d%H%M%S')
REF_LOG = os.environ.get("REF_LOG")
logger = get_logger(f"{REF_LOG}/GarBatchMensualesTarde.{FECHAHORA}")

# ARCHIVO MOVCON
OUTPUT_PATH = os.environ.get("OUTPUT_PATH")
MOVCON_FILE = f"{OUTPUT_PATH}/movcon.gar"

# --- Función principal ---
def main():
    logger.info("Inicio de proceso generador de movimientos contables mensuales")
    logger.info("Inicio programa gen_monthly_movcon.py")

    try:
        logger.info("Conectando a la base de datos Garantías OCI...")

        with connect_to_database(logger=logger) as connection:
            cursor = connection.cursor()

            logger.info("Obteniendo fecha de control (desde control_process)...")
            process_control_dates = get_process_control_date(logger, cursor)
            process_control_date = process_control_dates.get('process_date')

            monthly_movements = get_monthly_movements(logger, cursor, process_control_date)

            if monthly_movements:
                logger.info("Movimientos mensuales obtenidos correctamente")
                logger.info(f"Total de movimientos mensuales: {len(monthly_movements)}")
            else:
                logger.warning("No se encontraron movimientos mensuales para la fecha especificada.")
                return 0

            # Convertir process_control_date a formato yyyymmdd
            formatted_process_date = datetime.strptime(process_control_date, "%d/%m/%Y").strftime("%Y%m%d")

            logger.info("Generando archivo movcon.gar...")
            with open(MOVCON_FILE, "a") as file: # MODO APPEND (continuidad de escritura sobre el archivo movcon.gar que antes tiene escritos regs por movimientos diarios)
                for movement in monthly_movements:

                    register = (
                        f"{movement['guarantee']:013.0f}"
                        f"{movement['transaction']:04d}"
                        f"{movement['activation_date']}"
                        f"{movement['expiry_date']}"
                        f"{movement['amount']:017.5f}"
                        f"{formatted_process_date:8s}"
                        f"{movement['contract_type']:04d}"
                        f"{0.0:017.5f}"
                        f"{movement['currency']:03d}"
                        f"{movement['parity']:03d}\n"
                    )

                    file.write(register)

            logger.info("Archivo movcon.gar generado correctamente")

    except Exception as e:
        logger.error(f"Error al obtener los movimientos mensuales: {e}", exc_info=True)
        return 1

    finally:
        logger.info("Programa gen_movcon.py finalizado.")

if __name__ == "__main__":
    main()