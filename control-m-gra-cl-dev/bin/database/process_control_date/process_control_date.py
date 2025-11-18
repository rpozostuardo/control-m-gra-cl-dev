""" Script que obtiene las fechas de control """

def get_process_control_date(logger, cursor):
    """
    Obtiene la fecha PROCESS_DATE desde la tabla PROCESS_CONTROL.
    Retorna un diccionario con los valores formateados.
    """
    try:
        sql = """
            SELECT TO_CHAR(PROCESS_DATE, 'dd/mm/yyyy')
            FROM PROCESS_CONTROL
        """
        logger.debug(f"Ejecutando query: {sql.strip()}")
        cursor.execute(sql)

        row = cursor.fetchone()
        if not row:
            logger.warning("No se encontraron registros en PROCESS_CONTROL.")
            return None

        process_date = row[0]

        return {
            "process_date": process_date
        }

    except Exception as e:
        logger.error(f"Error al obtener las fechas de PROCESS_CONTROL: {e}", exc_info=True)
        raise

def update_process_control_date(logger, cursor, process_date):
    """
    Actualiza la fecha PROCESS_DATE en la tabla PROCESS_CONTROL.
    """
    try:
        sql = """
            UPDATE PROCESS_CONTROL
            SET PROCESS_DATE = TO_DATE(:process_date, 'dd/mm/yyyy')
        """
        logger.debug(f"Ejecutando query: {sql.strip()}")
        cursor.execute(sql, {"process_date": process_date})

    except Exception as e:
        logger.error(f"Error al actualizar la fecha de PROCESS_CONTROL: {e}", exc_info=True)
        raise