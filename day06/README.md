# Day 06: download buttons and a Bootstrap page

This is my day05 project (a Flask web app around a Metropolis simulation of an
Einstein solid, with pytest tests), copied and extended with the features my
classmates suggested in their review issues:

1. **Download CSV:** a button that saves the results table as a CSV file.
2. **Download PNG:** a button under each plot that saves it as a picture.
3. **A cleaner page made with Bootstrap:** the inputs, the results and each
   plot are in their own card.

The physics is unchanged. For the background, see the day03 README; for the
web app and the tests, see the day04/day05 README.

## How to run

From inside the `day06` folder, install the packages once:

```text
python -m pip install -r requirements.txt
```

Run the web app, then open http://127.0.0.1:5000 (stop it with Ctrl+C):

```text
python app.py
(or, from the repository's top folder: python day06\app.py)
```

Run the tests:

```text
python -m pytest
```

This works both from inside `day06` and from the repository's top folder.
The day06 test files end in `_day06` because `day04` has test files with the
same names, and pytest can't load two test files with the same name in one run.

The page loads Bootstrap from the internet. Without a connection the app still
works, but the page looks plain.

## How it works

### Download CSV

A new function in `app.py`, `results_csv(runs, exact)`, writes the results
table as a CSV file: a table in plain text, one line per row, values
separated by commas. Excel and Google Sheets can open it.

```text
start_total,simulated_mean,exact_mean,simulated_minus_exact
0,204.0331,203.3245,0.7086
266,204.0331,203.3245,0.7086
1000,204.0331,203.3245,0.7086
```

The file is not saved on the server. Like the plots, it is packed into base64
text and put straight into the button's link:

```html
<a href="data:text/csv;base64,..." download="metropolis_results.csv">Download CSV</a>
```

`data:text/csv;base64,` tells the browser that the link carries a whole CSV
file, and `download="..."` makes the browser save it under that name instead
of opening it.

### Download PNG

The plots are already pictures packed as base64 text (from day04). The same
text, in a link with `download="..."`, saves the picture as a PNG file. This
needed no new Python code, only one link under each plot in
`templates/index.html`.

### Bootstrap

Bootstrap is a ready-made style sheet. One line in the page's `<head>` loads
it:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css">
```

After that, elements get their look from Bootstrap's class names instead of
CSS I write myself. The page uses only these:

| Class name | What it does |
|---|---|
| `container` | keeps the page in a centred column |
| `card`, `card-header`, `card-body` | a white box with a title strip and a padded inside |
| `form-label`, `form-control` | neat labels and full-width input boxes |
| `btn btn-primary` | the solid blue Run button |
| `btn btn-outline-primary btn-sm` | the small outlined download buttons |
| `table` | the results table, with lines between the rows |
| `alert alert-danger` | the red error message |
| `img-fluid` | keeps each plot inside its card |
| `h4`, `h5` | make a heading look smaller, so it fits inside a card |
| `d-block` | puts each input's label on a line of its own |
| `my-4`, `mt-2`, `mt-4`, `mb-0`, `mb-3`, `mb-4` | space above or below (m = margin, t = top, b = bottom, y = both; the number is the size) |

The text on the page is the same as in day05. Only Bootstrap class names,
the cards and the download buttons were added, and the old `<style>` block
was removed, because Bootstrap now does the styling. Every new or changed
line of `templates/index.html` has a comment explaining it.

## Tests

All 22 tests pass: the 20 from day05, plus 2 new ones in `test_downloads_day06.py`.

| Test | What it checks |
|---|---|
| `test_results_csv_has_a_header_and_one_row_per_start` | the CSV has the column names, then one line per start, with each value in the right column |
| `test_page_has_the_download_buttons` | after a run, the page has the CSV button and a PNG button under each of the 3 plots |

The second test runs the whole app once with Flask's `test_client()`, which
sends a request to the app without starting a real server.

To check that the tests catch mistakes, I planted two bugs:

| Planted bug | Tests that failed |
|---|---|
| Two CSV columns swapped | 1 |
| One PNG button missing | 1 |

## Files

| File | What it is |
|---|---|
| `app.py` | The Flask web app; new: `results_csv()` for the CSV download |
| `templates/index.html` | The web page, restyled with Bootstrap; new: the download buttons |
| `Metropolis.py` | The business logic (unchanged) |
| `plots.py` | Draws the three plots (unchanged) |
| `make_data.py` | Generates `start_energies.csv`. Renamed from `make data.py`, because a Python file name with a space can't be imported. |
| `start_energies.csv` | The day03 data |
| `test_metropolis_day06.py`, `test_make_data_day06.py` | The day05 tests, renamed so they don't clash with the test files in `day04` |
| `test_downloads_day06.py` | New: tests for the download buttons |
| `requirements.txt` | The packages to install: Flask, matplotlib, pytest |

## Peer review

### Issues I received

| From | Suggestion | What I did |
|---|---|---|
| Rotem | download buttons for the results (CSV) and the plots (PNG); nicer styling | added the CSV button and a PNG button under each plot; restyled the page with cards |
| Uri | Bootstrap, a consistent look, clear sections and cards | restyled the page with Bootstrap, with a card for each section |

### Issues I opened

- [Maya's qPCR fold-change app](https://github.com/MayaMalka10/Assignments/issues/2): the tests pass. I suggested a `Day05` folder, moving
  the calculation out of `app.py`, a short top-level README, and a bar chart
  of the fold changes. 
- [Nila's PXRD Bragg calculator](https://github.com/Nila-Theo/assignments/issues/2): the app and tests work. I suggested two README
  fixes, keeping `__pycache__` out of the repository, and letting the user
  enter the lattice parameter and wavelength. 

## Interaction with AI

I used Claude for day06.

- **Reviews:** I pasted my classmates' terminal output and code, and asked
  what the errors meant and for short, friendly issues. I checked each point
  against their repository before posting, and removed points that didn't
  apply or made the issue too long.
- **The issues I received:** I asked Claude to implement my reviewers'
  suggestions "in concept but simpler", and chose minimal Bootstrap after
  asking it to explain what Bootstrap and its class names are.

### Prompts

```text
this is the first issue i got: [Rotem's issue] ... this is the second issue i have got: [the second issue]
```

```text
can we do what they offer in consept but simpler application?
```

```text
pls explain me bootstrap
```

```text
ok, so boostrap but be very minimal and explain each row in the code pls
```