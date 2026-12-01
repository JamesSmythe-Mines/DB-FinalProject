# Future Work
- [ ] 'featured' column in left-hand window
  - Might be too slow to do such a complicated join?
- [ ] Highlight rankings in middle panel that match filters
- [ ] Impliment front-end date bounding for the selectors
- [ ] Add details about search metrics to center panel

# Dataset Source
https://raw.githubusercontent.com/utdata/rwd-billboard-data/refs/heads/main/data-out/hot100_assignment.csv

# Initial Proposal
## Data
We have selected a dataset that collects Top 100 Billboard charts from 2026 all the way back to 1958. It contains over 300,000 rows, which meets the requirements for a Large dataset. Each row of the dataset has a unique date and ranking pair, meaning that any songs that charted multiple times are duplicated throughout the dataset, meaning there is a great deal of cleaning/decomposition for us to do in our Data Loading outcome.
## Application
Our application will be a music discovery and playlist building application. It will have three panels: On the left is a search/filter function that helps users discover music from the dataset with fun queries like; ‘what charted on this day 50 years ago?’, ‘show me all 1-hit-wonders’, or a more general search by artist name and song name with sorting by number of appearances on the charts, most years on the charts, or even a points-based scoring system. Then we will have a middle panel that shows the currently selected song, ranking and scoring info, and an ‘add to playlist’ button. Then, in the right panel of the application, the user will be able to manage a playlist composed of songs from the database. The first outcome we plan to produce is Data Loading. While our database is somewhat orderly already, the artist column has features with a wide variety of notation (‘x featuring y’, ‘x feat. y’, ‘x X y’, ‘x, y, and z’). We will decompose this multivalued column into a many-to-many crosslink-table that relates artists to the songs they’ve featured in, which will also produce the Table Structure outcome as we create tables to keep track of songs, chart appearances, artists, features (crosslink-table), and a playlist table.


# Software
Language: Python

UI toolkit: pyside6 + pyside6-designer
