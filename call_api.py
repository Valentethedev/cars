import requests
url = "http://127.0.0.1:8000/trims/"
data = {
    "marca": "Toyota",
    "modelo": "Corolla"
}

response = requests.post(url, json=data)

print("Status:", response.status_code)
print("Resposta bruta:", response.text) 