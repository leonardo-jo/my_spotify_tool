import spotipy
from spotipy.oauth2 import SpotifyOAuth
import json

# Define your Spotify API credentials
with open('client.json', encoding="utf-8") as f:
    config = json.load(f)

CLIENT_ID = config['CLIENT_ID']
CLIENT_SECRET = config['CLIENT_SECRET']
REDIRECT_URI = 'http://127.0.0.1:8888/callback' # We match this thing 
SCOPE = 'playlist-modify-public playlist-modify-private user-library-read'

# Authenticate and create a Spotipy client
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=SCOPE))
