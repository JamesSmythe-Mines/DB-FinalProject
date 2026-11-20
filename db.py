from datetime import date

from models import DetailedSong, PlaylistSong, Song, SortType


def filter_search(
    sortType: SortType,
    increasing: bool,
    top: int,
    startDate: date,
    endDate: date,
    artist: str,
    features: bool,
    title: str,
) -> list[Song]:
    raise NotImplementedError()


def n_hit_wonders(n: int) -> list[Song]:
    raise NotImplementedError()


def on_this_day(yearsAgo: int) -> list[Song]:
    raise NotImplementedError()


def get_minimum_date() -> date:
    raise NotImplementedError()


def get_maximum_date() -> date:
    raise NotImplementedError()


def get_playlist() -> list[PlaylistSong]:
    raise NotImplementedError()


def add_to_playlist(songId: int):
    raise NotImplementedError()


def get_song_details(songId: int) -> DetailedSong:
    raise NotImplementedError()
