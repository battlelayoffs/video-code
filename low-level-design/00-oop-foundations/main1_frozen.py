"""A frozen song refuses to change."""

from step1_dataclass import Song

song = Song("Song A", 95)
print(song)
song.seconds = 5
