#BRONZE LAYER
import requests
import time

#INSPECTION
#Selected URL: https://swapi.dev/

#I WILL CHOOSE PEOPLE FROM THE STARWARS_API


def extract_people_page(page_number):
    """
    Esta función obtiene un batch(página) de personajes

    Argumentos: Un número que corresponderá a una página

    Returns: list[dict] que es el batch de personajes, es la raw_data
             None si la petición falla
    
    """
    base_url = "https://swapi.dev/api/people/" #URL de base para acceder a la sección people
    url = f"{base_url}?page={page_number}" #se junta la base url y otra parte de la url que cambia la página según el input
    time.sleep(2)

    try:
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
          print("Error")
          return None
        else:
            return response.json()["results"] #Especifico que quiero la lista de results con los personajes
    except requests.RequestException:
        return None
 