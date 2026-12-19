#!/usr/bin/env python3
"""Draw the public figures from the aggregate CSV tables.

The script uses the Python standard library. It does not read episode files.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
ACK = "The robot evaluations in this work ran on the Positronic Robotics platform (https://positronic.ro)."

INK = "#1a1a1a"
MUTED = "#333333"
GRID = "#d9d4cc"
PAPER = "#fbf9f6"
BLUE = "#0072b2"
CLAY = "#d55e00"
GREEN = "#009e73"
ORANGE = "#e69f00"
SAND = "#e7e1d6"
FAIL = "#6e6a64"
FONT = "Helvetica, Arial, sans-serif"
PAGE_WIDTH = 760


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(name: str, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path = DATA / name
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def esc(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def exact_binomial_two_sided(successes: int, trials: int) -> float:
    """Two-sided probability for a fair binomial count."""
    if trials == 0:
        return 1.0
    threshold = math.comb(trials, successes)
    total = sum(math.comb(trials, index) for index in range(trials + 1) if math.comb(trials, index) <= threshold)
    return total / (2**trials)


def kappa(both_succeed: int, only_a: int, only_b: int, both_fail: int) -> float:
    total = both_succeed + only_a + only_b + both_fail
    if total == 0:
        raise ValueError("A paired table has no rows.")
    observed = (both_succeed + both_fail) / total
    expected = ((both_succeed + only_a) * (both_succeed + only_b) + (only_b + both_fail) * (only_a + both_fail)) / (
        total**2
    )
    if math.isclose(expected, 1.0):
        return 1.0
    return (observed - expected) / (1.0 - expected)


def pool(primary_a: float, count_a: int, primary_b: float, count_b: int) -> float:
    return (primary_a * count_a + primary_b * count_b) / (count_a + count_b)


def sample_sd(values: list[float]) -> float:
    mean = sum(values) / len(values)
    return math.sqrt(sum((value - mean) ** 2 for value in values) / (len(values) - 1))


def enrich_runs(rows: list[dict[str, str]]) -> list[dict[str, object]]:
    enriched = []
    for row in rows:
        molmo = pool(float(row["molmo_stage_2_primary"]), 50, float(row["molmo_lab_v5_primary"]), 55)
        robolab = pool(float(row["robolab_stage_2_primary"]), 50, float(row["robolab_lab_v5_primary"]), 55)
        total = (molmo + robolab) / 2.0
        recorded = float(row["recorded_total"])
        if abs(total - recorded) > 1e-12:
            raise SystemExit(f"Recomputed Total for {row['run_label']} differs from the recorded Total.")
        enriched.append({**row, "molmo_pool": molmo, "robolab_pool": robolab, "catalog_total": total})
    return enriched


def paired_statistics(rows: list[dict[str, str]], only_a: str, only_b: str, label: str) -> list[dict[str, object]]:
    statistics = []
    for row in rows:
        earlier = int(row[only_a])
        later = int(row[only_b])
        discordant = earlier + later
        statistics.append(
            {
                "test": label,
                "part": row["part"],
                "n": int(row["n"]),
                "both_succeed": int(row["both_succeed"]),
                "only_a": earlier,
                "only_b": later,
                "both_fail": int(row["both_fail"]),
                "kappa": kappa(int(row["both_succeed"]), earlier, later, int(row["both_fail"])),
                "discordant": discordant,
                "exact_binomial_p": exact_binomial_two_sided(earlier, discordant),
            }
        )
    return statistics


def no_query_same_image(runs: list[dict[str, object]]) -> list[dict[str, object]]:
    return [run for run in runs if run["image_group"] == "organizer_pin" and run["policy_query"] == "empty"]


def svg_document(width: int, height: int, title: str, body: str, desc: str = ACK) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img">\n'
        f"<title>{esc(title)}</title>\n"
        f"<desc>{esc(desc)}</desc>\n"
        f'<rect width="{width}" height="{height}" fill="{PAPER}"/>\n'
        f"{body}\n"
        f'<text x="24" y="{height - 16}" font-family="{FONT}" '
        f'font-size="12" fill="{MUTED}">{esc(ACK)}</text>\n'
        "</svg>\n"
    )


def text(x: float, y: float, size: int, fill: str, body: str, anchor: str = "start") -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" '
        f'font-size="{size}" fill="{fill}" text-anchor="{anchor}">{esc(body)}</text>\n'
    )


def rotated_text(x: float, y: float, size: int, fill: str, body: str) -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" fill="{fill}" '
        f'text-anchor="middle" transform="rotate(-90 {x:.1f} {y:.1f})">{esc(body)}</text>\n'
    )


def percent(count: int, total: int) -> str:
    return f"{100.0 * count / total:.1f}%"


def nominal_p(probability: float) -> str:
    return f"{probability:.4f}"


def write_figure(name: str, document: str) -> None:
    FIGURES.mkdir(exist_ok=True)
    (FIGURES / name).write_text(document)


def value_axis(
    left: float,
    top: float,
    plot_w: float,
    plot_h: float,
    y_max: float,
    label: str,
    ticks: list[tuple[float, str]],
) -> list[str]:
    lines = [rotated_text(16, top + plot_h / 2, 13, INK, label)]
    lines.append(
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="{INK}" stroke-width="1"/>\n'
    )
    lines.append(
        f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="{INK}"/>\n'
    )
    for tick, tick_label in ticks:
        y = top + plot_h - plot_h * tick / y_max
        lines.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" stroke="{GRID}"/>\n')
        lines.append(f'<line x1="{left - 5}" y1="{y:.1f}" x2="{left}" y2="{y:.1f}" stroke="{INK}"/>\n')
        lines.append(text(left - 8, y + 4, 12, MUTED, tick_label, "end"))
    return lines


def rate_ticks() -> list[tuple[float, str]]:
    return [(tick, f"{tick:.1f}") for tick in (0.0, 0.2, 0.4, 0.6)]


def vertical_bars(
    left: float,
    top: float,
    plot_w: float,
    plot_h: float,
    y_max: float,
    axis_name: str,
    labels: list[str],
    values: list[float],
    displays: list[str],
    colors: list[str],
    ticks: list[tuple[float, str]],
) -> list[str]:
    lines = value_axis(left, top, plot_w, plot_h, y_max, axis_name, ticks)
    slot = plot_w / len(labels)
    bar_w = min(44, slot * 0.46)
    for index, label in enumerate(labels):
        center = left + (index + 0.5) * slot
        bar_h = plot_h * values[index] / y_max
        y = top + plot_h - bar_h
        lines.append(
            f'<rect x="{center - bar_w / 2:.1f}" y="{y:.1f}" width="{bar_w:.1f}" '
            f'height="{bar_h:.1f}" fill="{colors[index]}"/>\n'
        )
        lines.append(text(center, y - 8, 13, INK, displays[index], "middle"))
        lines.append(text(center, top + plot_h + 20, 13, INK, label, "middle"))
    return lines


def series_bars(
    labels: list[str],
    values: list[float],
    displays: list[str],
    color: str,
    top: float,
    axis_name: str,
) -> list[str]:
    return vertical_bars(
        86,
        top,
        640,
        118,
        0.6,
        axis_name,
        labels,
        values,
        displays,
        [color] * len(labels),
        rate_ticks(),
    )


def horizon_figure(runs: list[dict[str, object]]) -> None:
    h15 = next(run for run in runs if run["run_label"] == "4 Dec H15")
    h8 = next(run for run in runs if run["run_label"] == "H8")
    parts = (
        ("Household", "molmo_stage_2_primary", "molmo_stage_2_successes", 50),
        ("Molmo lab", "molmo_lab_v5_primary", "molmo_lab_v5_successes", 55),
        ("RoboLab stage", "robolab_stage_2_primary", "robolab_stage_2_successes", 50),
        ("RoboLab lab", "robolab_lab_v5_primary", "robolab_lab_v5_successes", 55),
    )
    labels = [part[0] for part in parts]
    graded = {
        "H15": [float(h15[part[1]]) for part in parts],
        "H8": [float(h8[part[1]]) for part in parts],
    }
    binary = {
        "H15": [int(h15[part[2]]) / part[3] for part in parts],
        "H8": [int(h8[part[2]]) / part[3] for part in parts],
    }
    graded_text = {name: [f"{value:.3f}" for value in values] for name, values in graded.items()}
    binary_text = {
        "H15": [f"{int(h15[part[2]])}/{part[3]}" for part in parts],
        "H8": [f"{int(h8[part[2]])}/{part[3]}" for part in parts],
    }
    width, height = PAGE_WIDTH, 860
    lines = [
        text(24, 32, 18, INK, "Action horizon on 4 December"),
        text(24, 54, 13, MUTED, "Same organizer image. Graded primaries and binary success rates are separate."),
        text(86, 84, 14, INK, "A. Graded part primary"),
    ]
    lines.extend(series_bars(labels, graded["H15"], graded_text["H15"], BLUE, 100, "H15 graded"))
    lines.extend(series_bars(labels, graded["H8"], graded_text["H8"], CLAY, 268, "H8 graded"))
    lines.append(text(86, 440, 14, INK, "B. Binary success rate"))
    lines.extend(series_bars(labels, binary["H15"], binary_text["H15"], BLUE, 456, "H15 binary"))
    lines.extend(series_bars(labels, binary["H8"], binary_text["H8"], CLAY, 624, "H8 binary"))
    lines.append(f'<rect x="86" y="792" width="14" height="14" fill="{BLUE}"/>\n')
    lines.append(text(106, 804, 13, INK, "H15, 15 commands"))
    lines.append(f'<rect x="280" y="792" width="14" height="14" fill="{CLAY}"/>\n')
    lines.append(text(300, 804, 13, INK, "H8, 8 commands"))
    write_figure(
        "horizon_comparison.svg",
        svg_document(width, height, "Official action-horizon comparison", "".join(lines)),
    )


def open_circle(x: float, y: float) -> str:
    return (
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{PAPER}" stroke="{BLUE}" stroke-width="2.5"/>\n'
    )


def filled_circle(x: float, y: float, color: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{color}"/>\n'


def square_marker(x: float, y: float, color: str) -> str:
    return f'<rect x="{x - 7:.1f}" y="{y - 7:.1f}" width="14" height="14" fill="{color}"/>\n'


def diamond_marker(x: float, y: float, color: str) -> str:
    return (
        f'<polygon points="{x:.1f},{y - 8:.1f} {x + 8:.1f},{y:.1f} {x:.1f},{y + 8:.1f} {x - 8:.1f},{y:.1f}" '
        f'fill="{color}"/>\n'
    )


def run_marker(run: dict[str, object], x: float, y: float) -> str:
    if run["run_label"] == "H8":
        return square_marker(x, y, CLAY)
    if run["image_group"] == "source_rebuild":
        return diamond_marker(x, y, GREEN)
    if run["date"] == "2026-12-01":
        return open_circle(x, y)
    return filled_circle(x, y, BLUE)


def catalog_axis(left: float, top: float, plot_w: float, plot_h: float, y_max: float) -> list[str]:
    lines = [rotated_text(16, top + plot_h / 2, 13, INK, "Catalog Total")]
    lines.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="{INK}"/>\n')
    lines.append(
        f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="{INK}"/>\n'
    )
    for tick in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5):
        y = top + plot_h - plot_h * tick / y_max
        lines.append(f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}" stroke="{GRID}"/>\n')
        lines.append(text(left - 8, y + 4, 12, MUTED, f"{tick:.1f}", "end"))
    return lines


def plot_totals(
    runs: list[dict[str, object]],
    left: float,
    top: float,
    plot_w: float,
    plot_h: float,
    value_ys: list[float] | None = None,
) -> list[str]:
    y_max = 0.5
    lines = catalog_axis(left, top, plot_w, plot_h, y_max)
    step = plot_w / (len(runs) + 1)
    for index, run in enumerate(runs):
        total = float(run["catalog_total"])
        x = left + (index + 1) * step
        y = top + plot_h - plot_h * total / y_max
        lines.append(run_marker(run, x, y))
        label_y = y + 4 if value_ys is None else value_ys[index]
        lines.append(text(x + 12, label_y, 12, INK, f"{total:.4f}"))
        lines.append(text(x, top + plot_h + 22, 13, INK, str(run["run_label"]), "middle"))
    return lines


def variability_figure(runs: list[dict[str, object]]) -> None:
    selected = [run for run in runs if run["policy_query"] == "empty"]
    same = no_query_same_image(runs)
    totals = [float(run["catalog_total"]) for run in same]
    low, high = min(totals), max(totals)
    width, height = PAGE_WIDTH, 520
    left, top, plot_w, plot_h = 86, 78, 620, 250
    y_max = 0.5
    lines = [
        text(24, 32, 18, INK, "Empty-query catalog totals"),
        text(24, 54, 13, MUTED, "Open marker: 1 December, before the published 2 December simulator change."),
    ]
    band_top = top + plot_h - plot_h * high / y_max
    band_bottom = top + plot_h - plot_h * low / y_max
    value_ys = []
    for run in selected:
        total = float(run["catalog_total"])
        if total >= (low + high) / 2:
            value_ys.append(band_top - 16)
        else:
            value_ys.append(band_bottom + 30)
    lines.extend(plot_totals(selected, left, top, plot_w, plot_h, value_ys))
    lines.insert(
        2,
        (
            f'<rect x="{left}" y="{band_top:.1f}" width="{plot_w}" height="{max(band_bottom - band_top, 1):.1f}" '
            f'fill="{SAND}" stroke="{MUTED}" stroke-dasharray="4 3"/>\n'
        ),
    )
    lines.append(f'<rect x="24" y="400" width="18" height="12" fill="{SAND}" stroke="{MUTED}"/>\n')
    lines.append(text(48, 411, 13, INK, "Historical observed range of the three organizer-image H15 totals."))
    lines.append(text(48, 432, 13, INK, "Not a confidence interval. 1 December precedes the 2 December change."))
    lines.append(open_circle(32, 456))
    lines.append(text(48, 460, 13, INK, "1 Dec H15"))
    lines.append(filled_circle(150, 456, BLUE))
    lines.append(text(166, 460, 13, INK, "Later H15"))
    lines.append(diamond_marker(270, 456, GREEN))
    lines.append(text(286, 460, 13, INK, "E17, other image"))
    write_figure(
        "no_query_variability.svg",
        svg_document(width, height, "Historical no-query evaluation variability", "".join(lines)),
    )


def household_figure(rows: list[dict[str, str]]) -> None:
    phases = [row for row in rows if row["kind"] == "earliest_phase"]
    phases.sort(key=lambda row: int(row["count"]), reverse=True)
    width, height = 760, 460
    left, top, bar_max = 180, 78, 460
    row_h = 36
    lines = [
        text(32, 36, 18, INK, "Household earliest failure phase"),
        text(32, 58, 13, MUTED, "48 unsuccessful episodes of submission 18d99ba9086d6570."),
    ]
    for index, row in enumerate(phases):
        count = int(row["count"])
        y = top + index * row_h
        bar_w = bar_max * count / 48
        lines.append(text(left - 12, y + 16, 13, INK, row["label"], "end"))
        lines.append(f'<rect x="{left}" y="{y}" width="{bar_w:.1f}" height="22" fill="{BLUE}"/>\n')
        lines.append(text(left + bar_w + 8, y + 16, 13, INK, f"{count} ({100 * count / 48:.1f}%)"))
    write_figure(
        "household_failure_phases.svg",
        svg_document(width, height, "Household earliest-failure-phase distribution", "".join(lines)),
    )


def score_dotplot(runs: list[dict[str, object]]) -> None:
    width, height = PAGE_WIDTH, 500
    lines = [
        text(24, 32, 18, INK, "Five evaluation totals"),
        text(24, 54, 13, MUTED, "1 December precedes the published 2 December simulator change. E17 is a different image."),
    ]
    lines.extend(plot_totals(runs, 86, 78, 620, 250))
    lines.append(open_circle(32, 400))
    lines.append(text(48, 404, 13, INK, "1 Dec H15, before the change"))
    lines.append(filled_circle(280, 400, BLUE))
    lines.append(text(296, 404, 13, INK, "Later organizer H15"))
    lines.append(square_marker(470, 400, CLAY))
    lines.append(text(486, 404, 13, INK, "H8, same image"))
    lines.append(diamond_marker(32, 432, GREEN))
    lines.append(text(48, 436, 13, INK, "E17 source rebuild"))
    write_figure("score_dotplot.svg", svg_document(width, height, "Catalog totals by evaluation", "".join(lines)))


def stability_panel(
    rows: list[dict[str, str]],
    scope: str,
    labels: tuple[str, ...],
    top: float,
    heading: str,
    note: str,
) -> list[str]:
    selected = [row for row in rows if row["scope"] == scope]
    selected.sort(key=lambda row: int(row["successes"]))
    if len(selected) != len(labels):
        raise SystemExit(f"{scope} has {len(selected)} rows, not {len(labels)}.")
    total = sum(int(row["tasks"]) for row in selected)
    lines = [text(24, top, 15, INK, heading), text(24, top + 20, 13, MUTED, note)]
    left, bar_max = 210, 340
    for index, row in enumerate(selected):
        count = int(row["tasks"])
        y = top + 40 + index * 46
        bar_w = bar_max * count / total
        lines.append(text(left - 12, y + 18, 13, INK, labels[index], "end"))
        lines.append(f'<rect x="{left}" y="{y}" width="{max(bar_w, 2):.1f}" height="26" fill="{BLUE}"/>\n')
        lines.append(text(left + bar_w + 8, y + 18, 13, INK, f"{count} ({percent(count, total)})"))
    return lines


def task_stability_figure(rows: list[dict[str, str]]) -> None:
    width, height = PAGE_WIDTH, 620
    lines = [
        text(24, 32, 18, INK, "Task stability"),
        text(24, 54, 13, MUTED, "Each panel states its own sample. Shares use one decimal place."),
    ]
    lines.extend(
        stability_panel(
            rows,
            "three_runs_including_1_dec",
            ("Never", "One run", "Two runs", "All three"),
            84,
            "A. Three historical H15 runs, n = 210",
            "Includes 1 December, before the published 2 December simulator change.",
        )
    )
    lines.extend(
        stability_panel(
            rows,
            "post_update_4_dec_and_7_dec",
            ("Neither run", "One run", "Both runs"),
            340,
            "B. Post-update 4 December and 7 December, n = 210",
            "Same organizer image and empty query. 1 December is not in this panel.",
        )
    )
    write_figure(
        "task_stability.svg",
        svg_document(width, height, "Task-level stability for historical and post-update H15 runs", "".join(lines)),
    )


def household_reliability_figure(rows: list[dict[str, str]]) -> None:
    row = rows[0]
    total = int(row["n_household_tasks"])
    any_success = int(row["tasks_with_any_success"])
    all_three = int(row["tasks_with_all_three_successes"])
    bars = (
        ("Never succeeded", total - any_success),
        ("Succeeded on some dates", any_success - all_three),
        ("Succeeded on every date", all_three),
    )
    width, height = PAGE_WIDTH, 420
    left, top, bar_max = 250, 112, 340
    lines = [
        text(24, 32, 18, INK, "Household tasks across three H15 runs"),
        text(24, 54, 13, MUTED, f"n = {total}. One organizer image. Empty policy query."),
        text(24, 74, 13, MUTED, "Includes 1 December, before the published 2 December simulator change."),
    ]
    for index, (label, count) in enumerate(bars):
        y = top + index * 64
        bar_w = 0 if total == 0 else bar_max * count / total
        lines.append(text(left - 12, y + 18, 13, INK, label, "end"))
        lines.append(f'<rect x="{left}" y="{y}" width="{max(bar_w, 2):.1f}" height="26" fill="{BLUE}"/>\n')
        lines.append(text(left + bar_w + 8, y + 18, 13, INK, f"{count} ({percent(count, total)})"))
    write_figure(
        "household_reliability.svg",
        svg_document(width, height, "Household cross-run reliability", "".join(lines)),
    )


def simulator_figure(runs: list[dict[str, object]]) -> None:
    labels = ["1 Dec*" if run["date"] == "2026-12-01" else str(run["run_label"]) for run in runs]
    width, height = PAGE_WIDTH, 560
    lines = [
        text(24, 32, 18, INK, "Graded simulator pools"),
        text(24, 54, 13, MUTED, "Each bar is a graded pool, not a binary success rate."),
        text(86, 84, 14, INK, "Molmo graded pool"),
    ]
    lines.extend(
        vertical_bars(
            86,
            100,
            640,
            130,
            0.6,
            "Graded pool",
            labels,
            [float(run["molmo_pool"]) for run in runs],
            [f"{float(run['molmo_pool']):.3f}" for run in runs],
            [BLUE] * len(runs),
            rate_ticks(),
        )
    )
    lines.append(text(86, 286, 14, INK, "RoboLab graded pool"))
    lines.extend(
        vertical_bars(
            86,
            302,
            640,
            130,
            0.6,
            "Graded pool",
            labels,
            [float(run["robolab_pool"]) for run in runs],
            [f"{float(run['robolab_pool']):.3f}" for run in runs],
            [ORANGE] * len(runs),
            rate_ticks(),
        )
    )
    lines.append(text(24, 500, 13, MUTED, "* 1 December precedes the published 2 December simulator change."))
    write_figure(
        "simulator_comparison.svg",
        svg_document(width, height, "Graded simulator pools by evaluation", "".join(lines)),
    )


def workflow_figure() -> None:
    steps = (
        ("source_commit", "Public commit", "6dd1b5b50f51fd304596469072c096f5fe87f178"),
        ("dockerfile_sha256", "Dockerfile", "9c2729b52f2715cdcfeb8bbcbb156290e7dc2f021ecbaf9e65c0fe404dac4eba"),
        ("build_script_sha256", "Build script", "528d682146c34ec19cbcb7987e7f642af409ace6d9b2a51708f95253e9c47e2c"),
        ("runtime_base", "Runtime base", "sha256:ee99a0fe40c91570e87cd3e0b00321be7d480d470a49469fb8e6687deeacbb29"),
        ("submitted_image", "Submitted image", "sha256:0a961dba3054a8280934c70e541502441598ac1cf3c5ae11109610be1e181b4b"),
        ("submission", "Empty-query eval", "4a70bf933c0392ad"),
        ("catalog_total_display", "Catalog Total", "0.3373"),
    )
    full_total = "0.3372698417731694"
    width, height = PAGE_WIDTH, 560
    attributes = " ".join(f'data-{key}="{value}"' for key, _title, value in steps)
    lines = [
        text(24, 32, 18, INK, "Source build and evaluation"),
        text(24, 54, 13, MUTED, "Catalog Total is shown as 0.3373. The full recorded total is in the figure data."),
        (
            f'<g id="provenance" {attributes} data-catalog-total="{full_total}">\n'
        ),
    ]
    for index, (_key, title, value) in enumerate(steps):
        y = 78 + index * 60
        lines.append(f'<rect x="24" y="{y}" width="712" height="52" rx="4" fill="white" stroke="{BLUE}"/>\n')
        lines.append(text(36, y + 20, 13, INK, f"{index + 1}. {title}"))
        lines.append(text(36, y + 40, 13, MUTED, value))
    lines.append("</g>\n")
    desc = ACK + " Full recorded Catalog Total " + full_total + ". " + " ".join(
        f"{key} {value}" for key, _title, value in steps
    )
    write_figure(
        "build_workflow.svg",
        svg_document(width, height, "Source-based build and evaluation workflow", "".join(lines), desc),
    )


def paired_outcome_figure(repeat_test: dict[str, object], horizon_test: dict[str, object]) -> None:
    width, height = PAGE_WIDTH, 640
    lines = [
        text(24, 32, 18, INK, "Paired binary outcomes"),
        text(24, 54, 13, MUTED, "The same four colors mark the same outcome order in both panels."),
    ]
    lines.extend(
        paired_panel(
            repeat_test,
            ("Both", "4 Dec only", "7 Dec only", "Both fail"),
            78,
            "A. Repeated H15, 4 December versus 7 December",
        )
    )
    lines.extend(
        paired_panel(
            horizon_test,
            ("Both", "H15 only", "H8 only", "Both fail"),
            340,
            "B. 4 December H15 versus H8",
        )
    )
    legend_y = 582
    legend = (
        (GREEN, "Both succeed"),
        (BLUE, "First run only"),
        (CLAY, "Second run only"),
        (FAIL, "Both fail"),
    )
    for index, (color, label) in enumerate(legend):
        x = 24 + index * 180
        lines.append(f'<rect x="{x}" y="{legend_y}" width="14" height="14" fill="{color}"/>\n')
        lines.append(text(x + 20, legend_y + 12, 13, INK, label))
    write_figure(
        "paired_outcomes.svg",
        svg_document(width, height, "Paired binary outcomes for two official comparisons", "".join(lines)),
    )


def paired_panel(
    test: dict[str, object],
    labels: tuple[str, str, str, str],
    top: float,
    heading: str,
) -> list[str]:
    counts = (
        int(test["both_succeed"]),
        int(test["only_a"]),
        int(test["only_b"]),
        int(test["both_fail"]),
    )
    total = int(test["n"])
    if sum(counts) != total:
        raise SystemExit(f"{heading} counts do not sum to n.")
    probability = nominal_p(float(test["exact_binomial_p"]))
    lines = [
        text(24, top, 15, INK, heading),
        text(
            24,
            top + 20,
            13,
            MUTED,
            f"n = {total}. Nominal McNemar p = {probability}, conditional on these evaluations.",
        ),
    ]
    lines.extend(
        vertical_bars(
            86,
            top + 44,
            640,
            140,
            140,
            "Tasks",
            list(labels),
            [float(count) for count in counts],
            [str(count) for count in counts],
            [GREEN, BLUE, CLAY, FAIL],
            [(0, "0"), (40, "40"), (80, "80"), (120, "120")],
        )
    )
    return lines


def statistics_rows(
    runs: list[dict[str, object]],
    horizon_tests: list[dict[str, object]],
    repeat_tests: list[dict[str, object]],
) -> list[dict[str, object]]:
    same = no_query_same_image(runs)
    totals = [float(run["catalog_total"]) for run in same]
    rows: list[dict[str, object]] = [
        {
            "kind": "run_level",
            "name": "same_image_empty_query_n",
            "value": len(totals),
            "detail": "Unit is one full evaluation, not one episode.",
        },
        {
            "kind": "run_level",
            "name": "same_image_empty_query_mean",
            "value": sum(totals) / len(totals),
            "detail": "Mean of the three recorded totals.",
        },
        {
            "kind": "run_level",
            "name": "same_image_empty_query_min",
            "value": min(totals),
            "detail": "Lowest of the three totals.",
        },
        {
            "kind": "run_level",
            "name": "same_image_empty_query_max",
            "value": max(totals),
            "detail": "Highest of the three totals.",
        },
        {
            "kind": "run_level",
            "name": "same_image_empty_query_range",
            "value": max(totals) - min(totals),
            "detail": "Maximum minus minimum.",
        },
        {
            "kind": "run_level",
            "name": "same_image_empty_query_sample_sd",
            "value": sample_sd(totals),
            "detail": "Sample standard deviation of these three totals. It is not a standard error for a future run.",
        },
    ]
    for test in horizon_tests + repeat_tests:
        rows.append(
            {
                "kind": "paired_binary",
                "name": f"{test['test']}:{test['part']}",
                "value": test["exact_binomial_p"],
                "detail": (
                    f"kappa={test['kappa']:.6f}; discordant={test['discordant']}; "
                    f"only_a={test['only_a']}; only_b={test['only_b']}"
                ),
            }
        )
    return rows


def main() -> None:
    runs = enrich_runs(read_csv("stage2_v5_runs.csv"))
    horizon_tests = paired_statistics(read_csv("h15_h8_paired_outcomes.csv"), "h15_only", "h8_only", "h15_vs_h8")
    repeat_tests = []
    for row in read_csv("repeated_h15_paired_outcomes.csv"):
        repeat_tests.extend(
            paired_statistics([row], "only_earlier", "only_later", f"repeated_h15:{row['comparison']}")
        )
    horizon_figure(runs)
    variability_figure(runs)
    score_dotplot(runs)
    task_stability_figure(read_csv("task_stability.csv"))
    household_figure(read_csv("household_failure_modes.csv"))
    household_reliability_figure(read_csv("household_three_run_success.csv"))
    simulator_figure(runs)
    workflow_figure()
    repeat_post = next(
        row
        for row in repeat_tests
        if row["part"] == "all" and str(row["test"]).endswith("2026-12-04_vs_2026-12-07")
    )
    horizon_all = next(row for row in horizon_tests if row["part"] == "all")
    paired_outcome_figure(repeat_post, horizon_all)
    rows = statistics_rows(runs, horizon_tests, repeat_tests)
    write_csv("computed_statistics.csv", rows, ["kind", "name", "value", "detail"])
    overall = next(row for row in horizon_tests if row["part"] == "all")
    print(f"h15_vs_h8_p {overall['exact_binomial_p']:.6g}")
    print(f"h15_vs_h8_kappa {overall['kappa']:.6f}")
    same = no_query_same_image(runs)
    totals = [float(run["catalog_total"]) for run in same]
    print(f"same_image_mean {sum(totals) / len(totals):.12f}")
    print(f"same_image_sd {sample_sd(totals):.12f}")
    print(f"same_image_range {max(totals) - min(totals):.12f}")


if __name__ == "__main__":
    main()
