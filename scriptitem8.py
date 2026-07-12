import requests
from requests.auth import HTTPBasicAuth

url = "https://192.168.56.109/restconf/data/ietf-interfaces:interfaces"
headers = {"Accept": "application/yang-data+json"}

response = requests.get(url, auth=HTTPBasicAuth("cisco","cisco123!"), headers=headers, verify=False)

print("Respuesta cruda:", response.text)

try:
    print("Respuesta JSON:", response.json())
except Exception as e:
    print("Error al decodificar JSON:", e)
