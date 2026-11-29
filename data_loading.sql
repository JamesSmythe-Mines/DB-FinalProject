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

-- Rewrite "A (Featuring B)" into "A Featuring B" so the splitter can handle it
UPDATE raw_incr
SET artist = SUBSTR(artist, 1, INSTR(LOWER(artist), ' (feat'))
          || SUBSTR(artist, INSTR(LOWER(artist), ' (feat') + 2,
                    LENGTH(artist) - INSTR(LOWER(artist), ' (feat') - 2)
WHERE artist LIKE '% (feat%)';

UPDATE raw_incr
SET artist = SUBSTR(artist, 1, INSTR(LOWER(artist), ' (with '))
          || SUBSTR(artist, INSTR(LOWER(artist), ' (with ') + 2,
                    LENGTH(artist) - INSTR(LOWER(artist), ' (with ') - 2)
WHERE artist LIKE '% (with %)';

UPDATE raw_incr
SET artist = SUBSTR(artist, 1, INSTR(LOWER(artist), ' (duet '))
          || SUBSTR(artist, INSTR(LOWER(artist), ' (duet ') + 2,
                    LENGTH(artist) - INSTR(LOWER(artist), ' (duet ') - 2)
WHERE artist LIKE '% (duet %)';

UPDATE raw_incr
SET artist = SUBSTR(artist, 1, INSTR(LOWER(artist), ' (& '))
          || SUBSTR(artist, INSTR(LOWER(artist), ' (& ') + 2,
                    LENGTH(artist) - INSTR(LOWER(artist), ' (& ') - 2)
WHERE artist LIKE '% (& %)';

UPDATE raw_incr
SET artist = SUBSTR(artist, 1, INSTR(LOWER(artist), ' [duet '))
          || SUBSTR(artist, INSTR(LOWER(artist), ' [duet ') + 2,
                    LENGTH(artist) - INSTR(LOWER(artist), ' [duet ') - 2)
WHERE artist LIKE '% [duet %]';

UPDATE raw_incr
SET artist = SUBSTR(artist, 1, INSTR(LOWER(artist), ' [feat'))
          || SUBSTR(artist, INSTR(LOWER(artist), ' [feat') + 2,
                    LENGTH(artist) - INSTR(LOWER(artist), ' [feat') - 2)
WHERE artist LIKE '% [feat%]';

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
INSERT INTO delimiters VALUES (", "), (" & "), (" + "), (" x "), (" feat. "), (" with "), (" feat "), (" ft. "), (" featuring "), (" vs. "), (" duet with ");

-- TODO:
-- A (featuring B)
--      To fix: strip out parenthesis that match this case up front
-- A and B
-- & is dangerous: Simon & Garfunkel shouldn't be split up
-- X is dangerous: `Lil Nas X & Jack Harlow` becomes 'Lil Nas' and '& Jack Harlow'
--      To fix: replace Nas X with Nas-X, then swap back after
-- Case insensitivity like '$uicideBoy$' and '$uicideboy$'
-- are 'N Sync and *NSYNC different?
-- Some names, after filtering, start with spaces. Should strip whitespace on starts & ends

-- Errors:
-- 2Pac + Outlawz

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

) SELECT id, week, rank, title, TRIM(artist) AS artist, TRIM(featuring) AS featuring FROM recurse WHERE artist != '' AND ((recurse.featuring != '') or (recurse.remaining = ''));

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
SELECT DISTINCT artist.artist_id as artist_id, song_id from with_song_ids JOIN artist ON featuring = name;

ALTER TABLE with_song_ids DROP COLUMN featuring;

ALTER TABLE with_song_ids ADD COLUMN day TEXT;
ALTER TABLE with_song_ids ADD COLUMN month TEXT;
ALTER TABLE with_song_ids ADD COLUMN year TEXT;
ALTER TABLE with_song_ids ADD COLUMN date TEXT;

UPDATE with_song_ids SET year = substr(week, length(week)-3);
UPDATE with_song_ids SET month = substr(week, 0, instr(week, '/'));
UPDATE with_song_ids SET day = substr(week, length(month)+2, instr(substr(week, length(month)+2), '/')-1);

UPDATE with_song_ids SET date = year || '-' ||
	CASE WHEN length(month) = 1 THEN '0'||month ELSE month END
	|| '-' ||
	CASE WHEN length(day) = 1 THEN '0'||day ELSE day END;

INSERT INTO ranking(week, rank, song_id)
SELECT DISTINCT date as week, rank, song_id from with_song_ids;


DROP TABLE raw;
DROP TABLE raw_incr;
DROP TABLE artist_split;
DROP TABLE with_artist_ids;
DROP TABLE with_song_ids;
DROP TABLE delimiters;

DROP VIEW IF EXISTS song_sort;

CREATE TABLE song_sort AS
-- Referenced https://stackoverflow.com/a/36927721
WITH tally AS (
    WITH grp AS (
        WITH sequence AS (
            SELECT
                *,
                -- LAG(week) OVER(PARTITION BY song_id ORDER BY week) AS my_last_week
                -- (MAX(week) FROM ranking as r WHERE r.week < ranking.week) AS global_last_week
                CASE WHEN LAG(week) OVER(PARTITION BY song_id ORDER BY week) = (SELECT MAX(week) FROM ranking as r WHERE r.week < ranking.week) THEN 1 ELSE 0 END AS in_sequence
            FROM ranking
        )
        SELECT
            *,
            -- ROW_NUMBER() OVER (PARTITION BY song_id ORDER BY week) AS seq,
            -- ROW_NUMBER() OVER (PARTITION BY song_id, in_sequence ORDER BY week) AS seq_part,
            ROW_NUMBER() OVER (PARTITION BY song_id ORDER BY week) - ROW_NUMBER() OVER (PARTITION BY song_id, in_sequence ORDER BY week) AS grp_id
        FROM sequence
    )
    SELECT
        *,
        SUM(in_sequence) OVER (PARTITION BY grp_id, song_id) as tally_count
    FROM grp
)
SELECT
    song.song_id,
    song.title,
    song.artist_id,
    COUNT(*) AS num_charts,
    MAX(tally_count)+1 as most_charts_in_a_row,
    COUNT(DISTINCT strftime('%Y', tally.week)) AS years_charted,
    MIN(rank) AS top_charted_pos,
    SUM(100-rank) AS points
FROM song
JOIN tally ON song.song_id = tally.song_id
GROUP BY song.song_id;

CREATE INDEX idx_week ON ranking(week);
CREATE INDEX idx_charts ON song_sort(num_charts);
CREATE INDEX idx_charts_row ON song_sort(most_charts_in_a_row);
CREATE INDEX idx_years_charted ON song_sort(years_charted);
CREATE INDEX idx_top_charted ON song_sort(top_charted_pos);
CREATE INDEX idx_points ON song_sort(points);
