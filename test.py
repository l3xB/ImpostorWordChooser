import requests

def palabra_aleatoria_api():
    url = "https://random-word-api.herokuapp.com/word?lang=es"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if isinstance(data, list) and len(data) > 0:
            return data[0]
        else:
            return "No se encontró palabra"
    except Exception as e:
        return f"Error: {e}"

# Ejemplo de uso
if __name__ == "__main__":
    print("Palabra aleatoria desde API:", palabra_aleatoria_api())