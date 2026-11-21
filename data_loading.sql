DELETE FROM song;
DELETE FROM artist;
DELETE FROM features;
DELETE FROM ranking;
DELETE FROM playlist;

DROP TABLE IF EXISTS raw;
DROP TABLE IF EXISTS raw_incr;
DROP TABLE IF EXISTS artist_split;
DROP TABLE IF EXISTS with_artist_ids;

CREATE TABLE raw(
    week TEXT NOT NULL,
    ranking INTEGER NOT NULL,
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    last_week TEXT,
    peak_pos INTEGER,
    wks_chart INTEGER,
    PRIMARY KEY(week, ranking, title, artist)
);

.mode csv
-- REMOVED FOR TESTING
-- .import dataset.csv raw

-- remove header row
DELETE FROM raw WHERE week = 'CHART WEEK';

CREATE TABLE raw_incr(
    week TEXT NOT NULL,
    ranking INTEGER NOT NULL,
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    id INTEGER PRIMARY KEY
);

INSERT INTO raw_incr(week, ranking, title, artist) SELECT week, ranking, title, artist FROM raw;

-- ADDED FOR TESTING
DELETE FROM raw_incr;
INSERT INTO raw_incr(week, ranking, title, artist) VALUES
    ("1", 1, "title1", "A"),
    ("2", 2, "title2", "A, B"),
    ("3", 3, "title3", "A, B, C"),
    ("4", 4, "title4", "A & B, C")
;

CREATE TABLE artist_split AS
WITH RECURSIVE recurse (id, week, ranking, title, artist, featuring, remaining) AS (
    SELECT
        raw_incr.id as id,
        raw_incr.week as week,
        raw_incr.ranking as ranking,
        raw_incr.title as title,

        CASE
            WHEN raw_incr.artist LIKE '% feat. %'
            THEN SUBSTRING(raw_incr.artist, 1, INSTR(LOWER(raw_incr.artist), ' feat. ')-1)
            WHEN raw_incr.artist LIKE '% feat %'
            THEN SUBSTRING(raw_incr.artist, 1, INSTR(LOWER(raw_incr.artist), ' feat ')-1)
            WHEN raw_incr.artist LIKE '% featuring %'
            THEN SUBSTRING(raw_incr.artist, 1, INSTR(LOWER(raw_incr.artist), ' featuring ')-1)
            WHEN raw_incr.artist LIKE '%, %'
            THEN SUBSTRING(raw_incr.artist, 1, INSTR(raw_incr.artist, ', ')-1)
            WHEN raw_incr.artist LIKE '% & %'
            THEN SUBSTRING(raw_incr.artist, 1, INSTR(raw_incr.artist, ' & ')-1)
            WHEN raw_incr.artist LIKE '% vs. %'
            THEN SUBSTRING(raw_incr.artist, 1, INSTR(LOWER(raw_incr.artist), ' vs. ')-1)
            ELSE raw_incr.artist
        END AS artist,

        '' AS featuring,

        CASE
            WHEN raw_incr.artist LIKE '% feat. %'
            THEN SUBSTRING( SUBSTRING(raw_incr.artist, INSTR(LOWER(raw_incr.artist), ' feat. ')+7), 1)
            WHEN raw_incr.artist LIKE '% feat %'
            THEN SUBSTRING( SUBSTRING(raw_incr.artist, INSTR(LOWER(raw_incr.artist), ' feat ')+6), 1)
            WHEN raw_incr.artist LIKE '% featuring %'
            THEN SUBSTRING( SUBSTRING(raw_incr.artist, INSTR(LOWER(raw_incr.artist), ' featuring ')+11), 1)
            WHEN raw_incr.artist LIKE '%, %'
            THEN SUBSTRING( SUBSTRING(raw_incr.artist, INSTR(raw_incr.artist, ', ')+2), 1)
            WHEN raw_incr.artist LIKE '% & %'
            THEN SUBSTRING( SUBSTRING(raw_incr.artist, INSTR(raw_incr.artist, ' & ')+3), 1)
            WHEN raw_incr.artist LIKE '% vs. %'
            THEN SUBSTRING( SUBSTRING(raw_incr.artist, INSTR(LOWER(raw_incr.artist), ' vs. ')+5), 1)
            ELSE ''
        END AS remaining

        FROM raw_incr
    UNION ALL
    SELECT
        id, week, ranking, title, artist,
        CASE
            WHEN recurse.remaining LIKE '% feat. %'
            THEN SUBSTRING(recurse.remaining, 1, INSTR(LOWER(recurse.remaining), ' feat. ')-1)
            WHEN recurse.remaining LIKE '% feat %'
            THEN SUBSTRING(recurse.remaining, 1, INSTR(LOWER(recurse.remaining), ' feat ')-1)
            WHEN recurse.remaining LIKE '% featuring %'
            THEN SUBSTRING(recurse.remaining, 1, INSTR(LOWER(recurse.remaining), ' featuring ')-1)
            WHEN recurse.remaining LIKE '%, %'
            THEN SUBSTRING(recurse.remaining, 1, INSTR(recurse.remaining, ', ')-1)
            WHEN recurse.remaining LIKE '% & %'
            THEN SUBSTRING(recurse.remaining, 1, INSTR(recurse.remaining, ' & ')-1)
            WHEN recurse.remaining LIKE '% vs. %'
            THEN SUBSTRING(recurse.remaining, 1, INSTR(LOWER(recurse.remaining), ' vs. ')-1)
            ELSE recurse.remaining
        END AS featuring,
        CASE
            WHEN recurse.remaining LIKE '% feat. %'
            THEN SUBSTRING( SUBSTRING(recurse.remaining, INSTR(LOWER(recurse.remaining), ' feat. ')+7), 1)
            WHEN recurse.remaining LIKE '% feat %'
            THEN SUBSTRING( SUBSTRING(recurse.remaining, INSTR(LOWER(recurse.remaining), ' feat ')+6), 1)
            WHEN recurse.remaining LIKE '% featuring %'
            THEN SUBSTRING( SUBSTRING(recurse.remaining, INSTR(LOWER(recurse.remaining), ' featuring ')+11), 1)
            WHEN recurse.remaining LIKE '%, %'
            THEN SUBSTRING( SUBSTRING(recurse.remaining, INSTR(recurse.remaining, ', ')+2), 1)
            WHEN recurse.remaining LIKE '% & %'
            THEN SUBSTRING( SUBSTRING(recurse.remaining, INSTR(recurse.remaining, ' & ')+3), 1)
            WHEN recurse.remaining LIKE '% vs. %'
            THEN SUBSTRING( SUBSTRING(recurse.remaining, INSTR(LOWER(recurse.remaining), ' vs. ')+5), 1)
            ELSE ''
        END AS remaining
        FROM recurse WHERE recurse.remaining != ''
) SELECT id, week, ranking, title, artist, featuring FROM recurse WHERE artist != '' AND ((recurse.featuring != '') or (recurse.remaining = ''));

with all_artists AS (SELECT DISTINCT artist from artist_split UNION SELECT DISTINCT featuring AS artist FROM artist_split WHERE featuring != '')
INSERT INTO artist(name)
SELECT artist from all_artists;

CREATE TABLE with_artist_ids AS
SELECT artist_split.*, artist.artist_id FROM artist_split JOIN artist ON artist_split.artist = artist.name;

-- Now that we've got artist ids, drop the artist name column
ALTER TABLE with_artist_ids DROP COLUMN artist;

INSERT INTO song(title, artist_id)
SELECT DISTINCT title, artist_id FROM with_artist_ids;

-- DEBUG OUTPUTS
SELECT * FROM artist;
-- SELECT * FROM artist WHERE name LIKE '% VS. %';
