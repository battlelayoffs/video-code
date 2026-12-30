"""One title that is there, and one that isn't."""

from library import Library
from player import Song

library = Library()
library.add(Song("Song B", 200))
print(library.find("Song B"))
print(library.find("Song Z"))
