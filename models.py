from datetime import date
from enum import Enum


class Song:
    def __init__(self, id: int, artist: str, title: str, metric: int | None):
        self.id = id
        self.artist = artist
        self.title = title
        # The sorting metric
        # This is a number who's meaning depends on the SortType that it was yeilded from
        # i.e. If you search by CHARTS_IN_A_ROW, this number will be the number of charts in a row
        # None if the sorting metric is already included or non-numeric
        self.metric = metric


class PlaylistSong(Song):
    def __init__(
        self,
        playlistSeq: int,
        id: int,
        artist: str,
        title: str,
        metric: int | None,
    ):
        super().__init__(id, artist, title, metric)
        self.playlistSeq = playlistSeq


class ChartOccurence:
    def __init__(self, date: date, rank: int):
        self.date = date
        self.rank = rank


class DetailedSong(Song):
    def __init__(
        self,
        charts: list[ChartOccurence],
        id: int,
        artist: str,
        title: str,
        features: list[str],
    ):
        super().__init__(id, artist, title, None)
        self.charts = charts
        self.features = features


class SortType(Enum):
    CHARTS = 1
    MOST_CHARTS_IN_A_ROW = 2
    YEARS_CHARTED = 3
    ARTIST = 4
    TITLE = 5
    TOP_CHARTED = 6
    POINTS = 7
    def __str__(self):
        match (self):
            case self.CHARTS:
                return "Charts"
            case self.MOST_CHARTS_IN_A_ROW:
                return "Chart in a Row"
            case self.YEARS_CHARTED:
                return "Years Charted"
            case self.ARTIST:
                return "Artist Name"
            case self.TITLE:
                return "Song Title"
            case self.TOP_CHARTED:
                return "Top Chart Position"
            case self.POINTS:
                return "Points"

class FilterType(Enum):
    NORMAL = 1
    NHW = 2
    OTD = 3
