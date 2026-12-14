songs = []
for i in range(3):
    song= input('ENTER A SONG')
    songs.append(song)
songs.pop(-1)
songs.sort()
print(songs)