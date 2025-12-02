import requests

class INatClient:
    BASE_URL = 'https://api.inaturalist.org/v1/taxa'  # solo el endpoint base

    def __init__(self, user_agent='Heliantu/1.0'):
        self.user_agent = user_agent

    def headers(self):
        return {
            'Accept': 'application/json',
            'User-Agent': self.user_agent
        }

    def get_taxa(self, **params):
        try:
            resp = requests.get(self.BASE_URL, headers=self.headers(), params=params, timeout=15)
            resp.raise_for_status()  # lanza error si no es 200 OK
            return resp.json()
        except requests.exceptions.RequestException as e:
            print("Error al llamar la API:", e)
            return {'results': []}  # devuelve vacío en caso de error
 