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
DROP TABLE IF EXISTS known;
DROP TABLE IF EXISTS risky;
DROP TABLE IF EXISTS protected;
DROP TABLE IF EXISTS pieces;
DROP TABLE IF EXISTS performer;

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
INSERT INTO delimiters VALUES (", "), (" & "), (" + "), (" x "), (" feat. "), (" with "), (" feat "), (" ft. "), (" featuring "), (" vs. "), (" duet with "), (" and ");

-- ---------------------------------------------------------------------------
-- Protect band names that contain a delimeter ("Simon & Garfunkel", "Earth, Wind & Fire",
-- "Lil Nas X") so the splitter doesn't break them apart.
--
-- Rule: a performer name containing ", " " & " " x " or " and " is treated like one band name
-- UNLESS (a) it can be cut into two halves that are both known artists
-- ("Drake & 21 Savage", "Lil Nas X & Jack Harlow"), or (b) cutting at every one of those
-- delimeters gives pieces that are all known artists ("Metro Boomin, Future & Chris Brown").
-- Protected names get their spaces swapped for '~' (which never appears in the data),
-- so no delimeter can match inside them. The '~' is swapped back after the split.
-- ---------------------------------------------------------------------------

-- The delimeters that are sometimes part of a band's name
CREATE TABLE risky (delim TEXT);
INSERT INTO risky VALUES (', '), (' & '), (' x '), (' and ');

-- "Known" artist names: every performer string, plus every piece you get by splitting
-- performer strings ONLY on the safe delimeters (featuring, with, ...). That way
-- "Drake Featuring Metro Boomin" makes "metro boomin" known even if he never charted alone.
CREATE TABLE known AS
WITH RECURSIVE split(piece, rest) AS (
    SELECT NULL, LOWER(artist) FROM (SELECT DISTINCT artist FROM raw_incr)
    UNION ALL
    SELECT CASE WHEN delim IS NULL THEN TRIM(rest)
                ELSE TRIM(SUBSTR(rest, 1, INSTR(rest, delim) - 1)) END,
           CASE WHEN delim IS NULL THEN NULL
                ELSE SUBSTR(rest, INSTR(rest, delim) + LENGTH(delim)) END
    FROM split LEFT JOIN delimiters
        ON delim NOT IN (SELECT delim FROM risky)
       AND INSTR(split.rest, delim) = (
            SELECT MIN(INSTR(split.rest, d.delim)) FROM delimiters d
            WHERE d.delim NOT IN (SELECT delim FROM risky) AND INSTR(split.rest, d.delim) > 0)
    WHERE rest IS NOT NULL
)
SELECT DISTINCT piece AS name FROM split WHERE piece IS NOT NULL AND piece != '';
CREATE INDEX idx_known ON known(name);

CREATE TABLE protected AS
WITH candidates AS (

    -- Performer names with no "featuring"-style delimiter in them.
    -- Padded with spaces so a trailing " X" (Lil Nas X) still matches ' x '.

    SELECT DISTINCT artist AS name, ' ' || LOWER(artist) || ' ' AS padded
    FROM raw_incr
    WHERE NOT EXISTS (
        SELECT 1 FROM delimiters d
        WHERE d.delim NOT IN (SELECT delim FROM risky)
          AND INSTR(' ' || LOWER(artist) || ' ', d.delim) > 0
    )
),
cuts AS (
    -- Every place a risky delimiter appears (first occurrence of each)
    SELECT name, delim, INSTR(padded, delim) AS pos
    FROM candidates JOIN risky ON INSTR(padded, delim) > 0
),
halves AS (
    -- Positions are shifted by 1 because of the leading pad space
    SELECT name,
           LOWER(TRIM(SUBSTR(name, 1, pos - 2))) AS left_half,
           LOWER(TRIM(SUBSTR(name, pos + LENGTH(delim) - 1))) AS right_half
    FROM cuts
)
-- Keep the name whole unless SOME cut gives two halves that are both known artists
SELECT DISTINCT name FROM halves h
WHERE NOT EXISTS (
    SELECT 1 FROM halves h2
    WHERE h2.name = h.name
      AND h2.left_half IN (SELECT name FROM known)
      AND h2.right_half IN (SELECT name FROM known)
);

-- also unless splitting at EVERY risky delimiter gives pieces that are all known
-- artists ("Metro Boomin, Future & Chris Brown" is a collaboration, not a band).
CREATE TABLE pieces AS
WITH RECURSIVE split(name, piece, rest) AS (
    SELECT name, NULL, ' ' || LOWER(name) || ' ' FROM protected
    UNION ALL
    SELECT name,
           CASE WHEN delim IS NULL THEN TRIM(rest)
                ELSE TRIM(SUBSTR(rest, 1, INSTR(rest, delim) - 1)) END,
           CASE WHEN delim IS NULL THEN NULL
                ELSE ' ' || SUBSTR(rest, INSTR(rest, delim) + LENGTH(delim)) END
    FROM split LEFT JOIN risky
        ON INSTR(split.rest, delim) = (
            SELECT MIN(INSTR(split.rest, delim)) FROM risky WHERE INSTR(split.rest, delim) > 0)
    WHERE rest IS NOT NULL
)
SELECT name, piece FROM split WHERE piece IS NOT NULL;

DELETE FROM protected
WHERE NOT EXISTS (
    SELECT 1 FROM pieces
    WHERE pieces.name = protected.name AND pieces.piece NOT IN (SELECT name FROM known)
);

-- Swap spaces for '~' inside protected names (longest match first).
-- Done on the ~11k distinct performer strings rather than all 356k chart rows (much faster),
-- then mapped back. Run twice in case one string contains two protected names.
CREATE TABLE performer AS SELECT DISTINCT artist AS orig, artist AS fixed FROM raw_incr;
CREATE INDEX idx_performer_orig ON performer(orig);

UPDATE performer
SET fixed = (SELECT REPLACE(performer.fixed, p.name, REPLACE(p.name, ' ', '~'))
             FROM protected p WHERE INSTR(performer.fixed, p.name) > 0
             ORDER BY LENGTH(p.name) DESC LIMIT 1)
WHERE EXISTS (SELECT 1 FROM protected p WHERE INSTR(performer.fixed, p.name) > 0);

UPDATE performer
SET fixed = (SELECT REPLACE(performer.fixed, p.name, REPLACE(p.name, ' ', '~'))
             FROM protected p WHERE INSTR(performer.fixed, p.name) > 0
             ORDER BY LENGTH(p.name) DESC LIMIT 1)
WHERE EXISTS (SELECT 1 FROM protected p WHERE INSTR(performer.fixed, p.name) > 0);

UPDATE raw_incr SET artist = performer.fixed
FROM performer
WHERE performer.orig = raw_incr.artist AND performer.fixed != performer.orig;

-- DATA CLEANING SUMMARY
-- The PERFORMER column packs several artists into one string with many notations
-- ("A Featuring B", "A & B", "A, B & C", "A x B", "A (Featuring B)", "A Duet With B").
-- Cleaning steps, in order:
--   1. Rewrite paranthesized credits "A (Featuring B)" / "A [Duet With B]" into "A Featuring B".
--   2. Protect real band names containing a delimeter (Simon & Garfunkel, Earth, Wind & Fire,
--      Lil Nas X) by swapping their spaces for '~' so the splitter can't match inside them.
--   3. Split the performer string on every delimeter.
--   4. Trim whitespace and restore the '~' to spaces.
--   5. Merge artist names / song titles that differ only by capitalization ('2Pac' / '2pac'),
--      keeping the spelling used on the most chart rows.
--
-- Known limitations:
--   - Aliases are not merged: 'N Sync / *NSYNC, Tupac / 2Pac, Outlawz / The Outlawz.
--   - A few collaborations are kept as one name ("Justin Bieber & benny blanco") because
--     one half never appears anywhere else in the data. Search still finds them as it uses LIKE.
--   - "Tom Petty & The Heartbreakers With Stevie Nicks" splits off "The Heartbreakers" (1 song).
--   - Source typos are left as-is (e.g. "Portrai" for "Portrait").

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

) SELECT id, week, rank, title, TRIM(REPLACE(artist, '~', ' ')) AS artist, TRIM(REPLACE(featuring, '~', ' ')) AS featuring FROM recurse WHERE artist != '' AND ((recurse.featuring != '') or (recurse.remaining = ''));
-- SELECT * FROM artist_split ORDER BY id;

-- When the same artist is spelled with different capitalization ('2Pac' / '2pac'),
-- keep only the spelling that appears on the most chart rows.
WITH all_artists AS (
    SELECT artist AS name FROM artist_split
    UNION ALL
    SELECT featuring AS name FROM artist_split WHERE featuring != ''
),
spellings AS (
    SELECT name, COUNT(*) AS uses FROM all_artists GROUP BY name
)
INSERT INTO artist(name)
SELECT name FROM (
    SELECT name, MAX(uses) FROM spellings GROUP BY name COLLATE NOCASE
);

CREATE TABLE with_artist_ids AS
SELECT artist_split.*, artist.artist_id FROM artist_split JOIN artist ON artist_split.artist = artist.name COLLATE NOCASE;

-- Now that we've got artist ids, drop the artist name column
ALTER TABLE with_artist_ids DROP COLUMN artist;

INSERT INTO song(title, artist_id)
SELECT title, artist_id FROM (
    SELECT title, artist_id, MAX(uses) FROM (
        SELECT title, artist_id, COUNT(*) AS uses FROM with_artist_ids GROUP BY title, artist_id
    )
    GROUP BY title COLLATE NOCASE, artist_id
);

CREATE TABLE with_song_ids AS
SELECT with_artist_ids.*, song.song_id FROM with_artist_ids JOIN song ON with_artist_ids.title = song.title COLLATE NOCASE AND with_artist_ids.artist_id = song.artist_id;
ALTER TABLE with_song_ids DROP COLUMN title;
ALTER TABLE with_song_ids DROP COLUMN artist_id;

INSERT INTO features(artist_id, song_id)
SELECT DISTINCT artist.artist_id as artist_id, song_id from with_song_ids JOIN artist ON featuring = name COLLATE NOCASE;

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
DROP TABLE known;
DROP TABLE risky;
DROP TABLE protected;
DROP TABLE pieces;
DROP TABLE performer;

DROP TABLE IF EXISTS song_sort;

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
