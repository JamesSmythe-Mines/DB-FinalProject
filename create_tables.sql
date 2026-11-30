-- SQLITE3

DROP TABLE IF EXISTS song;
DROP TABLE IF EXISTS artist;
DROP TABLE IF EXISTS features;
DROP TABLE IF EXISTS ranking;
DROP TABLE IF EXISTS playlist;


CREATE TABLE artist (
    artist_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE COLLATE NOCASE
);

CREATE TABLE song (
    song_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL COLLATE NOCASE,
    artist_id INTEGER NOT NULL,
    FOREIGN KEY(artist_id) REFERENCES artist(artist_id),
    UNIQUE(title, artist_id)
);

CREATE TABLE ranking (
    week TEXT NOT NULL,
    rank INTEGER NOT NULL,
    song_id INTEGER NOT NULL,
    FOREIGN KEY(song_id) REFERENCES song(song_id),
    PRIMARY KEY(week, rank, song_id)
);

CREATE TABLE features (
    artist_id INTEGER NOT NULL,
    song_id INTEGER NOT NULL,
    FOREIGN KEY(artist_id) REFERENCES artist(artist_id),
    FOREIGN KEY(song_id) REFERENCES song(song_id),
    PRIMARY KEY(song_id, artist_id)
);

CREATE TABLE playlist (
    sequence INTEGER NOT NULL,
    song_id INTEGER NOT NULL,
    FOREIGN KEY(song_id) REFERENCES song(song_id)
)
