from spotify_auth import sp
import json

# Get current user's ID
user_id = sp.current_user()['id']

# Leemos todos los álbumes guardados por el usuario

results = sp.current_user_saved_albums(limit=50)
albums = results['items']
while results['next']:
    results = sp.next(results)
    albums.extend(results['items'])

print(f"Found {len(albums)} saved albums.")

album_ids = {}      # album_name:album_id
artists_albums = {} # artist_name:[album_name1, album_name2, ...]

for i in range(len(albums)):
    album_ids[albums[i]['album']['name'].lower().strip()] = albums[i]['album']['id']
    
    artist_name = albums[i]['album']['artists'][0]['name'].lower().strip()
    if artist_name not in artists_albums:
        artists_albums[artist_name] = []
    artists_albums[artist_name].append(albums[i]['album']['name'].lower().strip())

with open("album_ids.json", "w", encoding="utf-8") as file:
  json.dump(album_ids, file, indent=2, ensure_ascii=False)

with open("artists.json", "w", encoding="utf-8") as file:
  json.dump(artists_albums, file, indent=2, ensure_ascii=False)





