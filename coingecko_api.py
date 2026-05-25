''' Ejercicio 1: Correr APIs en Google Collab

Consignas

1. En Google Collab realizar una llamada
utilizando Curl a la API de Coingecko.

2. Crear una Nueva Celda. Ahí haremos un
requets a:
https://api.coingecko.com/api/v3/global

3. Dentro de ella correr el comando !curl
seguido de la url.

4. Correr la celda.

5. Hacer otra llamada. Esta Vez utilizando la
función requests de Python.
a. Tomar el Market Cap de Ethereum y
Bitcoin y sumarlos.
'''

#############################################################

"""
Laboratorio Adicional - Módulo 2
Autor: Mauro Filani
Fecha: Mayo 2026
Descripción: Consumo de la API de CoinGecko para obtener datos
             globales del mercado cripto y calcular el market cap
             combinado de Bitcoin y Ethereum.
"""

# IMPORTAMOS LAS LIBRERIAS NECESARIAS:
import requests
import json

# URL DE LA API DE COINGECKO:
URL = "https://api.coingecko.com/api/v3/global"

# REALIZAMOS LA SOLICITUD A LA API: 
respuesta = requests.get(URL) 

# VERIFICAMOS QUE LA SOLICTUD FUE EXITOSA:
print("Codigo de respuesta:", respuesta.status_code) 

# CONVERTIR LA RESPUESTA A JSON: 
datos = respuesta.json() 

# MOSTRAMOS EL JSON DE FORMA LEGIBLE: 
print(json.dumps(datos, indent=2)) 

# EXTRAEMOS EL MARKET CAP TOTAL EN USD:
market_cap_total = datos['data']['total_market_cap']['usd'] 

# EXTRAEMOS LOS % DE BITCOIN Y ETHEREUM: 
porcentaje_btc = datos['data']['market_cap_percentage']['btc']
porcentaje_eth = datos['data']['market_cap_percentage']['eth'] 

# CALCULAMOS EL MARKET CAP DE CADA UNO EN USD: 
market_cap_btc = market_cap_total * (porcentaje_btc / 100)
market_cap_eth = market_cap_total * (porcentaje_eth / 100) 

# SUMAMOS LOS DOS MARKET CAPS: 
suma_total = market_cap_btc + market_cap_eth

# MOSTRAMOS LOS RESULTADOS:
print(f"\nMarket Cap Bitcoin (USD):  ${market_cap_btc:,.2f}")
print(f"Market Cap Ethereum (USD): ${market_cap_eth:,.2f}")
print(f"Suma Total (USD):        ${suma_total:,.2f}") 