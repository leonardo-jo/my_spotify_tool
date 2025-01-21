# Spotify Playlist Aggregator

## Overview

The **Spotify Playlist Aggregator** is a Python script designed to consolidate all your saved albums and liked songs from your Spotify account into a single playlist. This allows you to easily shuffle and enjoy your entire collection without manually adding each track.

## Features

- **Aggregate Saved Albums:** Automatically fetches all tracks from your saved albums.
- **Include Liked Songs:** Incorporates all songs you've liked into the comprehensive playlist.
- **Remove Duplicates:** Ensures each song appears only once in the final playlist.
- **Batch Processing:** Adds songs in batches to optimize performance and adhere to Spotify's rate limits.

## Prerequisites

Before you begin, ensure you have the following:

1. **Python 3.6 or higher** installed on your system. You can download it from [here](https://www.python.org/downloads/).
2. A **Spotify account**.
3. **Spotify Developer Credentials** (Client ID and Client Secret). Follow the steps below to obtain them.

## Obtaining Spotify Developer Credentials

1. **Create a Spotify Developer Account:**
   - Visit the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/login).
   - Log in with your Spotify account credentials.
   - If you don't have a developer account, you'll be prompted to create one.

2. **Create a New Application:**
   - In the dashboard, click on **"Create an App"**.
   - Fill in the required details:
     - **App Name:** Choose a name for your application (e.g., `PlaylistAggregator`).
     - **App Description:** Provide a brief description.
   - Agree to the terms and click **"Create"**.

3. **Retrieve Your Credentials:**
   - Once the app is created, you'll see the **Client ID** and **Client Secret**.
   - **Important:** Keep your **Client Secret** confidential. Do not share it publicly.

4. **Set Redirect URI:**
   - Click on **"Edit Settings"** in your application's dashboard.
   - Under **"Redirect URIs"**, add: `http://localhost:8888/callback`
   - Click **"Add"** and then **"Save"**.

## Installation

Follow these steps to set up and run the script:

### 1. Clone the Repository or Download the Script

You can clone this repository using `git` or simply download the script file.

```bash
git clone https://github.com/jduc/spotify-playlist-aggregator.git
cd spotify-playlist-aggregator
```

*Alternatively, download the script directly and navigate to its directory.*

### 2. Install Required Python Packages

It's recommended to use a virtual environment to manage dependencies.

#### Using `venv`:

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### Install Dependencies:

```bash
pip install spotipy
```

### 3. Create the `client.json` Configuration File

Create a file named `client.json` in the root directory of the project. This file will store your Spotify API credentials.

#### Example `client.json`:

```json
{
    "CLIENT_ID": "your_spotify_client_id",
    "CLIENT_SECRET": "your_spotify_client_secret"
}
```

**Replace** `"your_spotify_client_id"` and `"your_spotify_client_secret"` with the actual values obtained from the Spotify Developer Dashboard.

*Ensure that `client.json` is **not** shared publicly to protect your credentials.*

### 4. Configure Redirect URI

Ensure that the redirect URI (`http://localhost:8888/callback`) is added to your Spotify application's settings as described in the [Obtaining Spotify Developer Credentials](#obtaining-spotify-developer-credentials) section.

## Usage

Run the script using Python to aggregate your saved songs into a single playlist.

```bash
python create_playlist.py
```

### What the Script Does:

1. **Authenticates with Spotify:**
   - Uses the credentials from `client.json` to authenticate.
   - Opens a browser window for you to authorize the application.

2. **Creates a New Playlist:**
   - Named "All My Saved Songs".
   - Description: "A compilation of all my saved albums and liked songs."
   - Set as **Private** by default. You can change this in the script if desired.

3. **Fetches and Aggregates Songs:**
   - Retrieves all tracks from your saved albums.
   - Retrieves all your liked songs.
   - Combines both lists, removing any duplicate tracks.

4. **Adds Songs to the Playlist:**
   - Adds the aggregated list of songs to the newly created playlist in batches of 100 to comply with Spotify's API limits.

5. **Completion Message:**
   - Informs you once all tracks have been successfully added.

## Notes

- **Rate Limiting:** Spotify enforces rate limits on API requests. The current script includes a `time.sleep(0.5)` delay between batches to mitigate this. If you encounter rate limit errors, consider increasing this delay or implementing an exponential backoff strategy.
  
- **Private vs. Public Playlists:** By default, the script creates a **private** playlist. To make it public, change the `public` parameter to `True` in the `sp.user_playlist_create` function.

- **Script Modifications:** Feel free to customize the script further to suit your needs, such as changing the playlist name or description.

## Troubleshooting

### **1. Rate Limit Error**

**Error Message:**
```
WARNING:root:Your application has reached a rate/request limit. Retry will occur after: 1
```

**Solution:**
- **Increase Delay:** Modify the `time.sleep(0.5)` to a higher value (e.g., `time.sleep(2)`) to reduce the frequency of API requests.
- **Implement Exponential Backoff:** Adjust the script to wait longer periods after encountering rate limits before retrying.

### **2. Authentication Issues**

**Symptoms:**
- Unable to authenticate.
- Browser window doesn't open for authorization.

**Solutions:**
- **Check Redirect URI:** Ensure that `http://localhost:8888/callback` is correctly set in both your Spotify application settings and the script.
- **Verify Credentials:** Ensure that `CLIENT_ID` and `CLIENT_SECRET` in `client.json` are correct.
- **Network Issues:** Ensure you have a stable internet connection.

### **3. Missing or Incorrect `client.json`**

**Symptoms:**
- Script cannot find `client.json`.
- Key errors related to `CLIENT_ID` or `CLIENT_SECRET`.

**Solutions:**
- **File Placement:** Ensure that `client.json` is in the same directory as the script.
- **Correct Formatting:** Ensure `client.json` is properly formatted JSON with correct keys (`CLIENT_ID` and `CLIENT_SECRET`).
- **Permissions:** Ensure that the script has permission to read `client.json`.

### **4. Duplicate Tracks Not Being Removed**

**Symptoms:**
- Playlist contains duplicate songs.

**Solutions:**
- **Set Operations:** The script uses `set` to remove duplicates. Ensure that all track URIs are correctly formatted and unique.
- **Modify Script:** Add additional checks or logging to verify that duplicates are being identified correctly.

## Contributing

Contributions are welcome! If you encounter any issues or have suggestions for improvements, feel free to open an issue or submit a pull request.

## License

This project is licensed under the [MIT License](LICENSE).

## Acknowledgements

- [Spotipy](https://spotipy.readthedocs.io/en/2.22.1/) - A lightweight Python library for the Spotify Web API.
- [Spotify Developer](https://developer.spotify.com/) - For providing the API used in this project.

---

*If you have any further questions or need assistance, feel free to reach out! Happy listening! 🎵*