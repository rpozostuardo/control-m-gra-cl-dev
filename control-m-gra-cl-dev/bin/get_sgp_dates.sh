#!/bin/bash
# Script que obtiene la fecha sgp

# Obtén el token
VAULT_TOKEN=$(curl --silent --request POST --data '{"role_id": "'"$ROLE_ID"'", "secret_id": "'"$SECRET_ID"'"}' \
https://vault-core-qa.fif.tech/v1/auth/approle/login | grep -o '"client_token":"[^"]*"' | sed 's/"client_token":"\([^"]*\)"/\1/')

if [ -z "$VAULT_TOKEN" ]; then
  echo "Error: No se pudo obtener el token de Vault."
  exit 1
fi

echo "El valor de VAULT_TOKEN es: $VAULT_TOKEN"

# Usa el token para obtener el secret y guarda el valor de API_KEY_SGP_PARAMETERS
API_KEY_SGP_PARAMETERS=$(curl --header "X-Vault-Token: $VAULT_TOKEN" --request GET \
https://vault-core-qa.fif.tech/v1/kv/clusters/core-cl-cross-scl1-qa-01-cluster/npts-qa-cl/shared/manual/api_keys/sgp_parameters | grep -o '"api_key_sgp_parameters":"[^"]*"' | sed 's/"api_key_sgp_parameters":"\([^"]*\)"/\1/')

if [ -z "$API_KEY_SGP_PARAMETERS" ]; then
  echo "Error: No se pudo obtener el valor de API_KEY_SGP_PARAMETERS."
  exit 1
fi

# Imprime el valor del secret
echo "El valor de API_KEY_SGP_PARAMETERS es: $API_KEY_SGP_PARAMETERS"

SGP_DATES=$(curl --location 'https://npts-cl-qa-priv.fif.tech/sgp/parameters/dates' \
--header "X-Country: CL" \
--header "X-Channel: Web" \
--header "X-Commerce: BANCO" \
--header "ApiKey: ${API_KEY_SGP_PARAMETERS}")

if [ -z "$SGP_DATES" ]; then
  echo "Error: La solicitud a la API SGP falló o la respuesta está vacía."
  exit 1
fi

read processDate calendarDate accountingDate <<< $(echo $SGP_DATES | jq -r '.businessDates | "\(.processDate) \(.calendarDate) \(.accountingDate)"')

echo "Fecha de proceso: $processDate"
echo "Fecha de calendario: $calendarDate"
echo "Fecha de proceso: $accountingDate"

# SGP_DATES='{"businessDates":{"processDate":"2025-02-21T00:00:00","calendarDate":"2025-02-21T00:00:00","accountingDate":"2025-02-21T00:00:00"}}'

echo $SGP_DATES > $REF_DATA/sgp_dates.txt