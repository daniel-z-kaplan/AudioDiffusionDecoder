from spotify_scraper import SpotifyClient

# Initialize client with rate limiting (default 0.5s between requests)
client = SpotifyClient()

# Get track info with enhanced metadata
track = client.get_track_info("https://open.spotify.com/track/10MpBpx64MNixmUMNj7f6b")
print(f"{track['name']} by {track['artists'][0]['name']}")

# Access new fields (when available)
print(f"Track #{track.get('track_number', 'N/A')} on disc {track.get('disc_number', 'N/A')}")
print(f"Popularity: {track.get('popularity', 'Not available')}")


print(track)
client.close()


