from datetime import date

from models import DetailedSong, PlaylistSong, Song, SortType


def filter_search(
    sortType: SortType,
    sortIncreasing: bool,
    top: int,
    startDate: date,
    endDate: date,
    artist: str,
    features: bool,
    title: str,
) -> list[Song]:
    # SELECT DISTINCT song.song_id, song.title, artist.name FROM song
    # JOIN ranking ON song.song_id = ranking.song_id
    # JOIN artist ON song.artist_id = artist.artist_id
    # JOIN features ON song.song_id = features.song_id
    # WHERE TRUE
    # AND ranking.rank > ?
    # AND ranking.week BETWEEN ? AND ?
    # AND LOWER(artist.name) LIKE LOWER('%' || ? || '%')
    # AND LOWER(song.title) LIKE LOWER('%' || ? || '%')
    # ;
    raise NotImplementedError()


def n_hit_wonders(n: int,
    sortType: SortType,
    sortIncreasing: bool) -> list[Song]:
    # SELECT * FROM song JOIN artist ON song.artist_id = artist.artist_id GROUP BY song.artist_id HAVING COUNT(*) = ?;
    raise NotImplementedError()


def on_this_day(yearsAgo: int,
    sortType: SortType,
    sortIncreasing: bool) -> list[Song]:
    # SELECT * FROM ranking WHERE week = (SELECT MAX(week) FROM ranking WHERE week < date('now', '-'||?||' year'));
    raise NotImplementedError()


def get_date_range() -> tuple[date]:
    # SELECT MIN(week), MAX(week) FROM ranking;
    raise NotImplementedError()


def get_playlist() -> list[PlaylistSong]:
    # SELECT sequence, song_id FROM playlist
    raise NotImplementedError()


def add_to_playlist(songId: int):
    # INSERT INTO playlist(song_id, sequence) VALUES (?, (SELECT COALESCE(MAX(sequence)+1, 0) FROM playlist));
    raise NotImplementedError()


def get_song_details(songId: int) -> DetailedSong:
    # SELECT song.song_id, title, artist.name FROM song JOIN artist ON song.artist_id = artist.artist_id WHERE song_id = ?;
    # SELECT artist.name FROM features JOIN artist ON features.artist_id = artist.artist_id WHERE song_id = ?;
    # SELECT week, rank FROM ranking WHERE song_id = ?;
    raise NotImplementedError()
