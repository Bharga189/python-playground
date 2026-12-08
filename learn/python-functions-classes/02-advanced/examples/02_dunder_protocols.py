"""Special methods hook objects into Python syntax and built-ins."""

class Vector:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)


print("repr:", repr(Vector(1, 2)))
print("str:", str(Vector(1, 2)))
print("sum:", Vector(1, 2) + Vector(3, 4))

# Equality and hashing agree, so vectors work as dict keys.
a = Vector(1, 2)
b = Vector(1, 2)
print("equal:", a == b, "same hash:", hash(a) == hash(b))
print("dict lookup:", {"point": "a"}.get("point"), {a: "first"}[b])
print("set dedupe:", len({a, b}))
print("not equal to a tuple:", a == (1, 2))


class Playlist:
    def __init__(self, songs: list[str]) -> None:
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    def __iter__(self):
        return iter(self._songs)

    def __contains__(self, song: str) -> bool:
        return song in self._songs

    def __getitem__(self, index: int) -> str:
        return self._songs[index]


playlist = Playlist(["intro", "verse", "chorus"])
print("len:", len(playlist))
print("iteration:", [song.upper() for song in playlist])
print("membership:", "chorus" in playlist, "bridge" in playlist)
print("indexing:", playlist[-1])

# A class that defines __eq__ without __hash__ becomes unhashable by default.
class Unhashable:
    def __eq__(self, other) -> bool:
        return isinstance(other, Unhashable)


try:
    hash(Unhashable())
except TypeError as exc:
    print("unhashable:", exc)
