import requests

def get_lyrics(artist, song):
    # URL format for the API
    url = f"https://api.lyrics.ovh/v1/{artist}/{song}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        return data.get("lyrics", "No lyrics found.")
    else:
        return "Error: Could not fetch lyrics. Check song or artist name!"

print("🎵 LYRICS FETCHER 🎵")
artist = input("Enter artist name: ")
song = input("Enter song title: ")

print("\nFetching lyrics...\n")
lyrics = get_lyrics(artist, song)

print("--------- LYRICS ---------\n")
print(lyrics)
print("\n---------------------------")
