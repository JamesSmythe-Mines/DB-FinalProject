from datetime import date
import sqlite3

from models import ChartOccurence, DetailedSong, PlaylistItem, Song, SortType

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
    startDate: str | None = None,
    endDate: str | None = None,
    artist: str | None = None,
    features: bool = False,
    title: str | None = None,
) -> list[Song]:
    query = """
    SELECT DISTINCT song_sort.*, artist.name FROM song_sort
    JOIN ranking ON song_sort.song_id = ranking.song_id
    JOIN artist ON song_sort.artist_id = artist.artist_id
    LEFT JOIN features ON song_sort.song_id = features.song_id
    LEFT JOIN artist fa ON features.artist_id = fa.artist_id
    WHERE TRUE"""
    params = {
        "rank": top,
        "start": startDate,
        "end": endDate,
        "artist": artist,
        "title": title,
    }

    if top:
        query += " AND song_sort.top_charted_pos <= :rank"
    if startDate and endDate:
        query += " AND ranking.week BETWEEN :start AND :end"
    elif startDate:
        query += " AND ranking.week > :start"
    elif endDate:
        query += " AND ranking.week < :end"
    if artist:
        if features:
            query += " AND (LOWER(artist.name) LIKE LOWER('%' || :artist || '%') OR LOWER(fa.name) LIKE LOWER('%' || :artist || '%'))"
        else:
            query += " AND LOWER(artist.name) LIKE LOWER('%' || :artist || '%')"
    if title:
        query += " AND LOWER(song_sort.title) LIKE LOWER('%' || :title || '%')"

    sortQuery, metric_col = sortConstructor(sortType, sortIncreasing)
    query += sortQuery

    # TODO Set a real limit, this is just for testing
    # query += " LIMIT 5000"

    print(query)
    print(params)

    cur.execute(query, params)

    # print("Intermediate")

    results = cur.fetchall()

    # print(results)

    songs = []

    id_col = song_sort_columns.index("song_id")
    title_col = song_sort_columns.index("title")
    artist_col = -1

    for item in results:
        songs.append(Song(
            id = item[id_col],
            artist = item[artist_col],
            title = item[title_col],
            metric = item[metric_col] if metric_col is not None else None,
        ))

    return songs

# if __name__ == "__main__":
#     print(filter_search(
#         SortType.CHARTS,
#         False,
#         # top=1,
#         # startDate = Date('1959-01-01'),
#         # endDate
#         ))


def n_hit_wonders(n: int,
    sortType: SortType,
    sortIncreasing: bool) -> list[Song]:
    query = """
        SELECT *
        FROM song_sort
        JOIN artist
        ON song_sort.artist_id = artist.artist_id
        WHERE song_sort.artist_id IN (
       	    SELECT artist_id
            FROM song_sort
            GROUP BY artist_id
            HAVING COUNT(*) = :n
    	)
        """
    params = {"n": n}

    sortQuery, metric_col = sortConstructor(sortType, sortIncreasing)
    query += sortQuery

    print(query)

    cur.execute(query, params)

    results = cur.fetchall()

    songs = []

    id_col = song_sort_columns.index("song_id")
    title_col = song_sort_columns.index("title")
    artist_col = -1

    for item in results:
        songs.append(Song(
            id = item[id_col],
            artist = item[artist_col],
            title = item[title_col],
            metric = item[metric_col] if metric_col is not None else None,
        ))

    return songs


def on_this_day(yearsAgo: int,
    sortType: SortType,
    sortIncreasing: bool) -> list[Song]:
    #
    query = """
        SELECT DISTINCT song_sort.*, artist.name FROM song_sort
        JOIN ranking ON song_sort.song_id = ranking.song_id
        JOIN artist ON song_sort.artist_id = artist.artist_id
        WHERE week = (SELECT MAX(week) FROM ranking WHERE week < date('now', '-'||:years||' year'))
        """
    params = {"years": yearsAgo}

    sortQuery, metric_col = sortConstructor(sortType, sortIncreasing)
    query += sortQuery

    print(query)

    cur.execute(query, params)

    results = cur.fetchall()

    songs = []

    id_col = song_sort_columns.index("song_id")
    title_col = song_sort_columns.index("title")
    artist_col = -1

    for item in results:
        songs.append(Song(
            id = item[id_col],
            artist = item[artist_col],
            title = item[title_col],
            metric = item[metric_col] if metric_col is not None else None,
        ))

    return songs


def get_date_range() -> tuple[date, date]:
    cur.execute("SELECT MIN(week), MAX(week) FROM ranking;")
    min, max = cur.fetchone()
    min, max = [date.fromisoformat(val) for val in (min, max)]
    return (min, max)


def get_playlist() -> list[PlaylistItem]:
    cur.execute("""
        SELECT sequence, artist.name, song.*
        FROM playlist
        JOIN song ON song.song_id = playlist.song_id
        JOIN artist ON song.artist_id = artist.artist_id;
    """)
    results = cur.fetchall()

    playlist: list[PlaylistItem] = []

    # print("Playlist:")
    # print(results)

    for item in results:
        playlist.append(PlaylistItem(item[0], Song(
            id = item[2],
            artist = item[1],
            title = item[3],
            metric = None,
        )))

    return playlist

def add_to_playlist(songId: int):
    cur.execute("""
        INSERT INTO playlist(song_id, sequence)
        VALUES (:song_id, (SELECT COALESCE(MAX(sequence)+1, 0) FROM playlist));
        """, {"song_id": songId})
    con.commit()


def get_song_details(songId: int) -> DetailedSong:
    cur.execute("""
        SELECT title, artist.name
        FROM song
        JOIN artist
        ON song.artist_id = artist.artist_id
        WHERE song_id = :song_id;
        """, {"song_id": songId})

    title, artist = cur.fetchone()

    cur.execute("""
        SELECT artist.name
        FROM features
        JOIN artist
        ON features.artist_id = artist.artist_id
        WHERE song_id = :song_id;
        """, {"song_id": songId})

    features: list[str] = [x[0] for x in cur.fetchall()]

    cur.execute("""
        SELECT week, rank
        FROM ranking WHERE song_id = :song_id
        ORDER BY week DESC;
        """, {"song_id": songId})

    rankings: list[tuple[date, int]] = cur.fetchall()
    charts = [ChartOccurence(x, y) for x, y in rankings]

    return DetailedSong(
        id = songId,
        title = title,
        artist = artist,
        features = features,
        charts = charts,
    )

def remove_from_playlist(sequence: int):

    cur.execute("DELETE FROM playlist WHERE sequence = :seq;", {"seq": sequence})

    # Close the gap: everything after the deleted song moves up one spot
    cur.execute("""
        UPDATE playlist SET sequence = sequence - 1
        WHERE sequence > :seq;
        """, {"seq": sequence})

    con.commit()

def move_up_in_playlist(sequence: int):

    # Only swap if both this song and the one above it exist
    # (does nothing for the first song in the list)
    cur.execute("""
        SELECT COUNT(*) FROM playlist
        WHERE sequence IN (:seq, :seq - 1);
        """, {"seq": sequence})

    if cur.fetchone()[0] != 2:
        return

    # Swap positions: this song takes sequence-1, the song above takes sequence
    cur.execute("""
        UPDATE playlist
        SET sequence = CASE WHEN sequence = :seq THEN :seq - 1 ELSE :seq END
        WHERE sequence IN (:seq, :seq - 1);
        """, {"seq": sequence})
    con.commit()


def move_down_in_playlist(sequence: int):

    # Moving song #3 down is the same as moving song #4 up
    move_up_in_playlist(sequence + 1)
