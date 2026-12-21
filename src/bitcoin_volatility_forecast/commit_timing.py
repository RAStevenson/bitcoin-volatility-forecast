"""Audit of the forecast log's timing claim against git history, the
claim that every forecast row was committed before its first target hour
ended: for every (origin, model) forecast group in results/forecasts.csv,
the commit that first added it, and which groups were first committed
after their first target hour completed. The daily run does this before
writing TIMING.md, so that file lists its exceptions instead of making a
blanket claim, and LIVE.md states how many there are;
scripts/run_verify_timing.py runs it as a standalone check."""
import re
import subprocess

import pandas as pd

FORECAST_LOG = "results/forecasts.csv"
COMMIT_MARK = "@@commit "

# Why a forecast day was committed late, keyed by its origin date, one
# full sentence for TIMING.md to print after the delay. A late day with no
# entry here gets run_note's sentence on what started its run and when;
# one with neither an entry nor a trigger in its commit subject is listed
# with no reason, never a guessed one.
LATE_COMMIT_REASONS = {
    "2026-09-03": "The machine that ran the daily job had an unplanned "
                  "restart.",
    "2026-12-20": "Coinbase's minute-by-minute price data showed no trades "
                  "between 16:04 and 18:13 UTC on 2026-12-19. The volatility "
                  "calculation counted those minutes as quiet and gave the "
                  "17:00 hour a volatility of exactly zero. The models are "
                  "fit on the log of volatility, and the log of zero has no "
                  "finite value. XGBoost, one of the eight models, could not "
                  "be fit on it, so every run on 2026-12-20 failed. Since "
                  "2026-12-21 the calculation counts a minute with no trades "
                  "as missing, and the 16:00 and 17:00 hours are now marked "
                  "missing.",
}


def parse_log(text):
    """Map each (origin, model) group to the (short sha, commit time,
    subject) of the first commit whose diff added one of its rows, from
    the output of `git log --reverse -p --unified=0` with a COMMIT_MARK
    format line carrying the hash, the time, and the subject.
    Only added lines are read, so the cost grows with what each commit
    changed rather than with the size of the file. A group re-added by a
    later commit (the log was rewritten whole before 2026-09-10) keeps
    its first commit."""
    first_commit_by_group, current_commit = {}, None
    for raw_line in text.splitlines():
        line = raw_line.rstrip("\r")
        if line.startswith(COMMIT_MARK):
            commit_hash, commit_time, *subject_part = (
                line[len(COMMIT_MARK):].split(maxsplit=2))
            current_commit = (commit_hash[:9],
                              pd.Timestamp(commit_time).tz_convert("UTC"),
                              subject_part[0] if subject_part else "")
        elif (current_commit and line.startswith("+") and not line.startswith("+++")
              and not line.startswith("+origin,")):
            csv_fields = line[1:].split(",")
            if len(csv_fields) >= 4:
                first_commit_by_group.setdefault((csv_fields[0], csv_fields[3]),
                                                 current_commit)
    return first_commit_by_group


def first_commits(root, path=FORECAST_LOG):
    """Run git in root and return parse_log's mapping for the forecast log
    at path, covering every commit that touched it."""
    git_log = subprocess.run(
        ["git", "log", "--reverse", f"--format={COMMIT_MARK}%H %cI %s", "-p",
         "--unified=0", "--", path],
        cwd=root, capture_output=True, text=True, check=True)
    return parse_log(git_log.stdout)


def late_groups(first_commit_by_group):
    """The forecast days whose rows were first committed after their first
    target hour completed, one dict per (origin, commit) with the minutes
    late and the number of models, oldest first. The first target hour
    starts an hour after the origin and completes an hour later, so the
    deadline is the origin plus two hours; a group committed before it
    was committed before every one of its target hours completed."""
    models_per_commit = {}
    for (origin, _model), (commit_hash, commit_time, subject) in (
            first_commit_by_group.items()):
        models_per_commit.setdefault((origin, commit_hash, commit_time, subject), 0)
        models_per_commit[(origin, commit_hash, commit_time, subject)] += 1
    late_days = []
    for (origin, commit_hash, commit_time, subject), n_models in sorted(
            models_per_commit.items()):
        deadline = pd.Timestamp(origin) + pd.Timedelta(hours=2)
        if commit_time >= deadline:
            late_days.append({
                "origin": pd.Timestamp(origin), "sha": commit_hash,
                "committed": commit_time, "models": n_models,
                "minutes_late": (commit_time - deadline).total_seconds() / 60,
                "subject": subject})
    return late_days


_TRIGGER_WORDS = {
    "schedule": "GitHub's scheduled trigger",
    "workflow_dispatch": "a dispatch from the author's machine",
    "local": "a run on the author's machine",
}


def run_note(subject):
    """One sentence on what started the run that made a commit and when,
    read from the trigger and start time the daily run writes into its
    commit subject since 2026-09-28, or None for a subject without them.
    A late day with no entry in LATE_COMMIT_REASONS gets this sentence,
    so a delayed trigger explains itself in TIMING.md."""
    # The start time carries its date when the run started on a later
    # day than its origin (a late run after midnight UTC).
    match = re.search(r"trigger (\S+), started ((?:\d{4}-\d\d-\d\d )?\d\d:\d\d) UTC",
                      subject or "")
    if not match:
        return None
    trigger_description = _TRIGGER_WORDS.get(match.group(1), match.group(1))
    return (f"The run that committed it was started by {trigger_description} "
            f"at {match.group(2)} UTC.")


def late_reason(late_day):
    """The sentence TIMING.md prints for why a late day was late: its entry
    in LATE_COMMIT_REASONS if it has one, else run_note's sentence on what
    started the run and when, else None. A late day with a reason is
    accounted for in the published record; one without is the case
    scripts/run_verify_timing.py fails on."""
    return (LATE_COMMIT_REASONS.get(f"{late_day['origin']:%Y-%m-%d}")
            or run_note(late_day.get("subject")))
