# test_downloads.py
# Tests for the day06 download buttons.
# Run with:   python -m pytest      (from the day06 folder)

import base64                  # to unpack the CSV from its base64 text

from app import app, results_csv   # the Flask app and the new CSV function


def test_results_csv_has_a_header_and_one_row_per_start():
    # Two made-up runs, shaped like the ones app.py builds.
    runs = [{"start_total": 0, "simulated": 204.03, "difference": 0.71},
            {"start_total": 266, "simulated": 202.5, "difference": -0.82}]

    # results_csv returns the file packed as base64; unpack it back to text.
    text = base64.b64decode(results_csv(runs, 203.32)).decode()
    lines = text.splitlines()      # one item per line of the file

    assert lines[0] == "start_total,simulated_mean,exact_mean,simulated_minus_exact"   # the column names
    assert lines[1] == "0,204.0300,203.3200,0.7100"     # first run, 4 decimals each
    assert lines[2] == "266,202.5000,203.3200,-0.8200"  # second run, negative difference kept
    assert len(lines) == 3                              # header + one line per run


def test_page_has_the_download_buttons():
    # Run the whole app once, as a browser would, with a short run (1000
    # steps, so the test is fast). app.test_client() sends requests to the
    # app without starting a real server.
    page = app.test_client().post("/", data={
        "n": "100", "q_totals": "0, 1000", "theta": "2.5", "steps": "1000", "seed": "0",
    }).get_data(as_text=True)      # the finished page, as text

    assert 'download="metropolis_results.csv"' in page   # the CSV button
    assert page.count("Download PNG") == 3                # one button under each of the 3 plots