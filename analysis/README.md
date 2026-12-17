# Figure script

`render_figures.py` reads the CSV files in `data/` and writes the SVG files in `figures/`. One file, `paired_outcomes.svg`, draws the post-update H15 pair and the H15 versus H8 pair.

```bash
python3 analysis/render_figures.py
```

The script uses the Python standard library. It recomputes the catalog totals, Cohen's kappa, and the exact two-sided binomial probability of each discordant split.

The grade-test rows in `data/recorded_grade_tests.csv` stay as recorded summaries. The script does not recompute them. The signed ranks need the private grade pairs.

`data/bootstrap_catalog.csv` records a stratified paired bootstrap. The episode scores used for that interval are not in this repository. The interval is conditional on two observed runs. It is not a confidence interval for a future run.

The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro).
