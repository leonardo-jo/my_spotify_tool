import spotipy
from spotipy.oauth2 import SpotifyOAuth
import time
import json

# Define your Spotify API credentials
with open('client.json') as f:
    config = json.load(f)
CLIENT_ID = config['CLIENT_ID']
CLIENT_SECRET = config['CLIENT_SECRET']
REDIRECT_URI = 'http://127.0.0.1:8888/callback' # We match this thing 
SCOPE = 'playlist-modify-public playlist-modify-private user-library-read'

# Authenticate and create a Spotipy client
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID,
                                               client_secret=CLIENT_SECRET,
                                               redirect_uri=REDIRECT_URI,
                                               scope=SCOPE))

# Get current user's ID
user_id = sp.current_user()['id']

# Create a new playlist
playlist_name = "All My Saved Songs"
playlist_description = "A compilation of all my saved albums and liked songs."
#playlist = sp.user_playlist_create(user=user_id, name=playlist_name, public=False, description=playlist_description)
playlist = sp.current_user_playlist_create(
    name=playlist_name, 
    public=False, 
    description=playlist_description
)

playlist_id = playlist['id']
print(f"Created playlist '{playlist_name}'")

# Function to get all tracks from saved albums
def get_saved_albums_tracks(sp):
    tracks = []
    results = sp.current_user_saved_albums(limit=50)
    albums = results['items']
    while results['next']:
        results = sp.next(results)
        albums.extend(results['items'])
    
    for item in albums:
        album = item['album']
        album_tracks = sp.album_tracks(album['id'])['items']
        for track in album_tracks:
            tracks.append(track['uri'])
    return tracks

# Function to get all liked songs
def get_liked_songs(sp):
    tracks = []
    results = sp.current_user_saved_tracks(limit=50)
    saved_tracks = results['items']
    while results['next']:
        results = sp.next(results)
        saved_tracks.extend(results['items'])
    
    for item in saved_tracks:
        track = item['track']
        tracks.append(track['uri'])
    return tracks

# Retrieve all tracks
print("Fetching tracks from saved albums...")
album_tracks = get_saved_albums_tracks(sp)
print(f"Found {len(album_tracks)} tracks from saved albums.")

print("Fetching liked songs...")
liked_tracks = get_liked_songs(sp)
print(f"Found {len(liked_tracks)} liked tracks.")

# Combine and remove duplicates
all_tracks = list(set(album_tracks + liked_tracks))
print(f"Total unique tracks to add: {len(all_tracks)}")

# Function to add tracks in batches (max 100 per request)
def add_tracks_to_playlist(sp, playlist_id, tracks):
    for i in range(0, len(tracks), 100):
        batch = tracks[i:i+100]
        sp.playlist_add_items(playlist_id, batch)
        print(f"Added tracks {i+1} to {i+len(batch)}")
        time.sleep(0.5)  # To respect rate limits

# Add all tracks to the new playlist
print(f"Adding tracks to playlist '{playlist_name}'...")
add_tracks_to_playlist(sp, playlist_id, all_tracks)
print("All tracks have been added successfully!")


