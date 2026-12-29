# POCKET

A Python command-line "pocket-sized" money tracker for checking monthly income against food, rent, and travel budgets, evaluating savings status, and projecting 6-month leftover savings.

## Current Features

- Prompts for user name, monthly income (requiring a value greater than `0`), and category budgets (`Food`, `Rent`, and `Travel`).
- Collects savings status using `match`/`case` input handling (`yes`/`y` or `no`/`n`).
- Prints a formatted budget table alongside leftover, daily (`// 30`), remainder (`% 30`), or over-budget totals.
- Evaluates budget flags (`Over budget`, `Healthy budget`, `Treat allowed`), an overall status (`Comfortable`, `Okay`, `Tight`, or `Over budget`), and a budgeting tip.
- Offers an optional 6-month savings projection when `left_over > 0`, with support for skipping one month (`1–6`, or `0` for none).

## Requirements

- Python 3.10+ (uses `match`/`case` syntax). No external dependencies.

## Usage

Run the script from the repository root:

```bash
python pocket.py
