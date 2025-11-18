#!/usr/bin/env python3
import os
import sys
import requests
import json
from config.settings import ENDPOINT_VAULT, PATH_VAULT_APIKEY_SGP, SGP_API_URL, ROLE_ID, SECRET_ID

def get_sgp_dates(save_in_file=False):
    """Obtiene fechas desde la API SGP usando Vault."""

    if not ROLE_ID or not SECRET_ID:
        raise ValueError("ROLE_ID o SECRET_ID no definidos.")

    # 1️⃣ Obtener token de Vault
    payload = {"role_id": ROLE_ID, "secret_id": SECRET_ID}
    r = requests.post(ENDPOINT_VAULT, json=payload)
    r.raise_for_status()
    vault_token = r.json().get("auth", {}).get("client_token")
    if not vault_token:
        raise ValueError("No se pudo obtener el token de Vault")

    # 2️⃣ Obtener secret API_KEY_SGP_PARAMETERS
    headers = {"X-Vault-Token": vault_token}
    r = requests.get(PATH_VAULT_APIKEY_SGP, headers=headers)
    r.raise_for_status()
    api_key = r.json().get("data", {}).get("api_key_sgp_parameters")
    if not api_key:
        raise ValueError("No se pudo obtener API_KEY_SGP_PARAMETERS")

    # 3️⃣ Llamar a la API SGP
    headers = {
        "X-Country": "CL",
        "X-Channel": "Web",
        "X-Commerce": "BANCO",
        "ApiKey": api_key,
    }
    r = requests.get("https://npts-cl-qa-priv.fif.tech/sgp/parameters/dates", headers=headers)
    r.raise_for_status()
    sgp_dates = r.json()

    # 4️⃣ Extraer fechas
    # business_dates = sgp_dates.get("businessDates", {})
    # process_date = business_dates.get("processDate")
    # calendar_date = business_dates.get("calendarDate")
    # accounting_date = business_dates.get("accountingDate")

    # 5️⃣ Guardar JSON en archivo
    if save_in_file:
        output_file = os.path.join(os.getenv("REF_DATA"), "sgp_dates.txt")
        with open(output_file, "w") as f:
            json.dump(sgp_dates, f)

    return sgp_dates