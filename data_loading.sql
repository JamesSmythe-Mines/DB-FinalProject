DELETE FROM song;
DELETE FROM artist;
DELETE FROM features;
DELETE FROM ranking;
DELETE FROM playlist;

DROP TABLE IF EXISTS raw;
DROP TABLE IF EXISTS raw_incr;
DROP TABLE IF EXISTS artist_split;
DROP TABLE IF EXISTS with_artist_ids;
DROP TABLE IF EXISTS with_song_ids;

CREATE TABLE raw(
    week TEXT NOT NULL,
    rank INTEGER NOT NULL,
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    last_week TEXT,
    peak_pos INTEGER,
    wks_chart INTEGER,
    PRIMARY KEY(week, rank, title, artist)
);

.mode csv
-- REMOVED FOR TESTING
.import dataset.csv raw

-- remove header row
DELETE FROM raw WHERE week = 'CHART WEEK';

CREATE TABLE raw_incr(
    week TEXT NOT NULL,
    rank INTEGER NOT NULL,
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    id INTEGER PRIMARY KEY
);

INSERT INTO raw_incr(week, rank, title, artist) SELECT week, rank, title, artist FROM raw;

-- ADDED FOR TESTING
-- DELETE FROM raw_incr;
-- INSERT INTO raw_incr(week, rank, title, artist) VALUES
--     ("1", 1, "title1", "A"),
--     ("2", 2, "title2", "A, B"),
--     ("3", 3, "title3", "A, B, C"),
--     ("4", 4, "title4", "A & B, C"),
--     ("5", 5, "title5", "A, B & C"),
--     ("5", 5, "title5", "A, B & C feat D")
-- ;

CREATE TABLE IF NOT EXISTS delimiters (
    delim TEXT
);
DELETE FROM delimiters;
INSERT INTO delimiters VALUES (", "), (" & "), (" X "), (" feat. "), (" with "), (" feat "), (" ft. "), (" featuring "), (" vs. ");

-- TODO:
-- A (featuring B)
-- A and B
-- A & B

CREATE TABLE artist_split AS
WITH RECURSIVE recurse (id, week, rank, title, artist, featuring, remaining) AS (
    SELECT
        id, week, rank, title,

        CASE
            WHEN delim is NULL
            THEN artist
            ELSE SUBSTRING(artist, 1, INSTR(LOWER(raw_incr.artist), delim)-1) END
            AS artist,

        '' AS featuring,

        CASE
            WHEN delim is NULL
            THEN ''
            ELSE SUBSTRING(artist, INSTR(LOWER(raw_incr.artist), delim)+length(delim)) END
            AS remaining

    FROM
        raw_incr LEFT OUTER JOIN
        delimiters
        ON INSTR(LOWER(raw_incr.artist), delim) = (
            SELECT MIN(INSTR(LOWER(raw_incr.artist), delim))
            FROM delimiters
            WHERE INSTR(LOWER(raw_incr.artist), delim) > 0
        )

    UNION ALL

    SELECT
        id, week, rank, title, artist,

        CASE
            WHEN delim is NULL
            THEN remaining
            ELSE SUBSTRING(remaining, 1, INSTR(LOWER(remaining), delim)-1) END
            AS featuring,

        CASE
            WHEN delim is NULL
            THEN ''
            ELSE SUBSTRING(remaining, INSTR(LOWER(remaining), delim)+length(delim)) END
            AS remaining

    FROM
        recurse LEFT OUTER JOIN
        delimiters
        ON INSTR(LOWER(recurse.remaining), delim) = (
            SELECT MIN(INSTR(LOWER(recurse.remaining), delim))
            FROM delimiters
            WHERE INSTR(LOWER(recurse.remaining), delim) > 0
        )
        WHERE remaining != ''

) SELECT id, week, rank, title, artist, featuring FROM recurse WHERE artist != '' AND ((recurse.featuring != '') or (recurse.remaining = ''));

-- SELECT * FROM artist_split ORDER BY id;

with all_artists AS (SELECT DISTINCT artist from artist_split UNION SELECT DISTINCT featuring AS artist FROM artist_split WHERE featuring != '')
INSERT INTO artist(name)
SELECT artist from all_artists;

CREATE TABLE with_artist_ids AS
SELECT artist_split.*, artist.artist_id FROM artist_split JOIN artist ON artist_split.artist = artist.name;

-- Now that we've got artist ids, drop the artist name column
ALTER TABLE with_artist_ids DROP COLUMN artist;

INSERT INTO song(title, artist_id)
SELECT DISTINCT title, artist_id FROM with_artist_ids;

CREATE TABLE with_song_ids AS
SELECT with_artist_ids.*, song.song_id FROM with_artist_ids JOIN song ON with_artist_ids.title = song.title AND with_artist_ids.artist_id = song.artist_id;

ALTER TABLE with_song_ids DROP COLUMN title;
ALTER TABLE with_song_ids DROP COLUMN artist_id;

INSERT INTO features(artist_id, song_id)
SELECT DISTINCT featuring AS artist_id, song_id from with_song_ids;

ALTER TABLE with_song_ids DROP COLUMN featuring;

INSERT INTO ranking(week, rank, song_id)
SELECT DISTINCT week, rank, song_id from with_song_ids;
