""" Script que obtiene los movimientos diarios para una fecha dada """

def get_daily_movements(logger, cursor, process_date):
    """
    Obtiene los movimientos diarios para una fecha dada.
    Retorna una lista de diccionarios con los movimientos diarios.
    """
    try:
        sql = """
            SELECT
                DM.TRANSACTION,
                DM.GUARANTEE,
                G.CONTRACT_TYPE,
                TO_CHAR(G.ACTIVATION_DATE, 'ddmmyyyy') AS ACTIVATION_DATE,
                NVL(TO_CHAR(G.GUARANTEE_EXPIRY_DATE, 'ddmmyyyy'), '00000000') AS EXPIRY_DATE,
                DM.AMOUNT,
                NVL(DM.CURRENCY,0) AS CURRENCY,
                NVL(DM.PARITY,0) AS PARITY
            FROM DAILY_MOVEMENTS DM, GUARANTEE G
            WHERE TRUNC(DM.MOVEMENTS_DATE) = TO_DATE(:process_date, 'dd/mm/yyyy')
              AND DM.GUARANTEE = G.CODE
        """

        logger.debug(f"Ejecutando query: {sql.strip()}")
        cursor.execute(sql, {"process_date": process_date})
        rows = cursor.fetchall()

        if not rows:
            return None

        # Obtener nombres de columnas automáticamente desde el cursor
        columns = [col[0].lower() for col in cursor.description]

        # Convertir a lista de diccionarios
        results = [dict(zip(columns, row)) for row in rows]

        return results

    except Exception as e:
        logger.error(f"Error al obtener los movimientos diarios: {e}", exc_info=True)
        raise

