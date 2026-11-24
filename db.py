from datetime import date
import sqlite3

from models import DetailedSong, PlaylistSong, Song, SortType

con = sqlite3.connect("music.sqlite")
cur = con.cursor()

song_sort_columns = ("song_id", "title", "artist_id", "num_charts", "most_charts_in_a_row", "years_charted", "top_charted_pos", "points")

def sortConstructor(sortType: SortType, sortIncreasing: bool) -> tuple[str,int|None]:
    column = None
    metric = None
    match sortType:
        case SortType.CHARTS:
            column = "song_sort.num_charts"
            metric = song_sort_columns.index("num_charts")
        case SortType.MOST_CHARTS_IN_A_ROW:
            column = "song_sort.most_charts_in_a_row"
            metric = song_sort_columns.index("most_charts_in_a_row")
        case SortType.YEARS_CHARTED:
            column = "song_sort.years_charted"
            metric = song_sort_columns.index("years_charted")
        case SortType.ARTIST:
            column = "artist.name"
        case SortType.TITLE:
            column = "song_sort.title"
        case SortType.TOP_CHARTED:
            column = "song_sort.top_charted_pos"
            metric = song_sort_columns.index("top_charted_pos")
        case SortType.POINTS:
            column = "song_sort.points"
            metric = song_sort_columns.index("points")
    if column:
        return " ORDER BY " + column + (" ASC" if sortIncreasing else " DESC"), metric
    else:
        print(f"Unknown sort type: {sortType}")
        exit(1)

# UNTESTED
def filter_search(
    sortType: SortType,
    sortIncreasing: bool,
    top: int | None = None,
    startDate: date | None = None,
    endDate: date | None = None,
    artist: str | None = None,
    features: bool = False,
    title: str | None = None,
) -> list[Song]:
    query = """
    SELECT DISTINCT song_sort.*, artist.name FROM song_sort
    JOIN ranking ON song_sort.song_id = ranking.song_id
    JOIN artist ON song_sort.artist_id = artist.artist_id
    JOIN features ON song_sort.song_id = features.song_id
    JOIN artist fa ON features.artist_id = fa.artist_id
    WHERE TRUE"""
    params = {
        "rank": top,
        "start": startDate,
        "end": endDate,
        "artist": artist,
        "title": title,
    }

    if top:
        query += " AND ranking.rank > :rank"
    if startDate and endDate:
        query += " AND ranking.week BETWEEN :start AND :end"
    elif startDate:
        query += " AND ranking.week > :start"
    elif endDate:
        query += " AND ranking.week < :end"
    elif artist:
        if features:
            query += " AND (LOWER(artist.name) LIKE LOWER('%' || :artist || '%') OR LOWER(fa.name) LIKE LOWER('%' || :artist || '%'))"
        else:
            query += " AND LOWER(artist.name) LIKE LOWER('%' || :artist || '%')"
    elif title:
        query += " AND LOWER(song.title) LIKE LOWER('%' || :title || '%')"

    sortQuery, metric_col = sortConstructor(sortType, sortIncreasing)
    query += sortQuery

    # TODO Set a real limit, this is just for testing
    query += " LIMIT 20"

    print(query)

    cur.execute(query, params)

    results = cur.fetchall()

    print(results)

    songs = []

    id_col = song_sort_columns.index("song_id")
    title_col = song_sort_columns.index("title")
    artist_col = -1

    for item in results:
        songs.append(Song(
            id = item[id_col],
            artist = item[artist_col],
            title = item[title_col],
            metric = item[metric_col],
        ))

    return songs

if __name__ == "__main__":
    print(filter_search(SortType.CHARTS, False))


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
