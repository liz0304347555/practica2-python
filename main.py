import requests

def obtener_ip():
    response = requests.get("https://api.ipify.org?format=json")
    data = response.json()
    return data["ip"]

if __name__ == "__main__":
    print("Tu IP pública es:", obtener_ip())