"""Two likes for one song."""

from library import Library
from player import Song

library = Library()
library.add(Song("Song B", 200))
print(library.like("Song B"))
print(library.like("Song B"))
