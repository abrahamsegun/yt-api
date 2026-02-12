import requests
import json
import os
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("api_key")
channel_handle = os.getenv("channel_handle")

url = f'https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={channel_handle}&key={api_key}' 
def get_playlistId(url):
    try:
        response = requests.get(url)
        # print(response)
        response.raise_for_status()

        data = response.json()
        # print(json.dumps(data, indent=4))

        channel_playlistId = data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        # print(channel_playlistId)
        return channel_playlistId
    except requests.exceptions.RequestException as e:
        raise e
    
if __name__ == "__main__":
    get_playlistId(url)