import requests

print("insira o ip")
iplocalizacao = input()
resp = requests.get(f"http://ip-api.com/json/{iplocalizacao}")
if resp.status_code == 200:
    data = resp.json()
    if data.get("status") == "success":
        cidade = data.get("city")
        estado = data.get("regionName")  
        pais = data.get("country")
        lat = data.get("lat")
        lon = data.get("lon")
        isp = data.get("isp")
        print(f"{cidade} — {estado} — {pais}")
        print(f"Coordenadas: {lat}, {lon}")
        print("ISP:", isp)
    else:
        print("Consulta falhou:", data.get("message"))
else:
    print("Erro HTTP:", resp.status_code)