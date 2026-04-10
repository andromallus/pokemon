from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    pokemon_data = None
    error = None
    # Por defecto mostramos a Pikachu si no hay búsqueda
    search_query = request.form.get('search_query', 'pikachu').lower().strip()

    if request.method == 'POST' and request.form.get('search_query'):
        search_query = request.form.get('search_query').lower().strip()

    try:
        # Llamada a la PokeAPI
        api_url = f'https://pokeapi.co/api/v2/pokemon/{search_query}'
        response = requests.get(api_url)

        if response.status_code == 200:
            data = response.json()
            pokemon_data = {
                'name': data['name'].capitalize(),
                'height': data['height'] / 10,  # Convertir a metros
                'weight': data['weight'] / 10,  # Convertir a kilogramos
                'image': data['sprites']['other']['official-artwork']['front_default'],
                'types': [t['type']['name'].capitalize() for t in data['types']],
                'id': data['id']
            }
        else:
            error = "Pokémon no encontrado. ¡Intenta con otro nombre o ID!"
    except Exception as e:
        error = "Hubo un problema al conectar con la API."

    return render_template('index.html', pokemon=pokemon_data, error=error)

if __name__ == '__main__':
    app.run(debug=True, port=5000)