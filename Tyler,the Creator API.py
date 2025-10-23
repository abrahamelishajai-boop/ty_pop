import spotipy
import pandas as pd
import seaborn as sn
from spotipy.oauth2 import SpotifyClientCredentials

auth_manager = SpotifyClientCredentials(client_id="7173d565e05344449e7c8d5889447102",client_secret="34b8c6ed9d3e473381b77f078737f9a6")
sp = spotipy.Spotify(auth_manager=auth_manager)

ty_id = ("4V8LLVI7PbaPR0K2TGSxFF")
popularity = []
release_time = []
ty_albums = sp.artist_albums(ty_id)

list_of_songs = []

for item in ty_albums['items']:
    album_id = (item['id'])

    for track in sp.album_tracks(album_id)['items']:
        trackp = sp.track(track['id'])
        list_of_songs.append(trackp)




print(list_of_songs)

name_of_songs = []
for song in list_of_songs:
    popularity.append(song['popularity'])
    name_of_songs.append(song['name'])
    release_time.append(song['album']['release_date'])


print(popularity)


print(list_of_songs[0]['name'] + 'has a popularity of' + str(popularity[0]) + release_time[0])
tyler_pop = pd.DataFrame({'name':name_of_songs,'popularity': popularity,'release_time': release_time})
tyler_pop.to_csv('tyler_pop.csv')
