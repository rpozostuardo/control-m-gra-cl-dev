import os
from datetime import datetime
from database.connection_db import connect_to_database
from database.process_control_date.process_control_date import get_process_control_date
from database.accounting_movements.daily_movements import get_daily_movements
from rules_and_constants import is_valid_movement
from utils.logger import get_logger
from utils.sgp_dates import get_sgp_dates

FECHAHORA = datetime.now().strftime('%Y%m%d%H%M%S')
REF_LOG = os.environ.get("REF_LOG")
logger = get_logger(f"{REF_LOG}/GarBatchDiariosTarde.{FECHAHORA}")

# ARCHIVO MOVCON
OUTPUT_PATH = os.environ.get("OUTPUT_PATH")
MOVCON_FILE = f"{OUTPUT_PATH}/movcon.gar"

# --- Función principal ---
def main():
    logger.info("Inicio de proceso generador de movimientos contables")
    logger.info("Inicio programa gen_movcon.py")

    try:
        logger.info("Conectando a la base de datos Garantías OCI...")

        with connect_to_database(logger=logger) as connection:
            logger.info("Conexión a BD establecida correctamente")

            cursor = connection.cursor()

            logger.info("Obteniendo fecha de control (desde control_process)...")
            process_control_dates = get_process_control_date(logger, cursor)
            process_control_date = process_control_dates.get('process_date')

            logger.info(f"Fecha obtenida - PROCESS_DATE: {process_control_date}")

            daily_movements = get_daily_movements(logger, cursor, process_control_date)

            if daily_movements:
                logger.info("Movimientos diarios obtenidos correctamente")
                logger.info(f"Total de movimientos diarios: {len(daily_movements)}")
            else:
                logger.warning("No se encontraron movimientos diarios para la fecha especificada.")
                return 1

            # Convertir process_control_date a formato yyyymmdd
            formatted_process_date = datetime.strptime(process_control_date, "%d/%m/%Y").strftime("%Y%m%d")

            movements_count = 0
            movements_invalid = 0
            logger.info("Generando archivo movcon.gar...")
            with open(MOVCON_FILE, "w") as file:
                for movement in daily_movements:

                    if not is_valid_movement(movement['contract_type'], movement['transaction']):
                        logger.warning("Movimiento no válido")
                        movements_invalid += 1
                        continue

                    register = (
                        f"{movement['guarantee']:013.0f}"
                        f"{movement['transaction']:04d}"
                        f"{movement['activation_date']}"
                        f"{movement['expiry_date']}"
                        f"{movement['amount']:017.5f}"
                        f"{formatted_process_date:8s}"
                        f"{movement['contract_type']:04d}"
                        f"{movement['amount']:017.5f}"     # <-- si 'monto2' es otro campo, cámbialo
                        f"{movement['currency']:03d}"
                        f"{movement['parity']:03d}\n"
                    )

                    movements_count += 1

                    file.write(register)

            logger.info("Archivo movcon.gar generado correctamente")
            logger.info(f"Total de movimientos validos: {movements_count}")
            logger.info(f"Total de movimientos invalidos: {movements_invalid}")
            total_movements = len(daily_movements)
            logger.info(f"Total de movimientos: {total_movements}")

    except Exception as e:
        logger.error(f"Error al obtener los movimientos diarios: {e}", exc_info=True)
        return 1
    finally:
        logger.info("Programa gen_movcon.py finalizado.")

if __name__ == "__main__":
    main()