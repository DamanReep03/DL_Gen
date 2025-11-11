#this doesn't work, just trying stuff out


import requests

def search_yts_movie(query):
    url = "https://yts.mx/api/v2/movie_details.json"
    params = {"query_term": query, 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.75 Safari/537.36'}

    try:
        response = requests.get(url, params=params, timeout=30, verify=False)
        response.raise_for_status()  # raise error if status != 200
        data = response.json()

        movies = data.get("data", {}).get("movies", [])
        if not movies:
            print(f"No results found for '{query}'")
            return None

        # Return the first movie's JSON data
        movie = movies[0]
        return movie

    except requests.exceptions.RequestException as e:
        print("Error connecting to YTS:", e)
        return None


if __name__ == "__main__":
    user_query = input("Enter movie name to search: ").lower()
    movie_data = search_yts_movie(user_query)

    if movie_data:
        print("\nMovie JSON Data:")
        print(movie_data)
