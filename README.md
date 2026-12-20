# Social Slot Planner

Catch overlapping posts on the same account before handing a cross-region schedule to a publisher.

## Run

Use Python 3.10 or later. Projects that use named time zones require the system IANA time-zone database or the optional Python tzdata package. From this project directory, run:

```sh
python3 scripts/run.py example.json
python3 check.py
```

Copy `example.json` and replace its values with your own. The tool prints JSON to standard output. Malformed input exits with status 2 and a message on standard error. All provided examples are synthetic.

## Input and output

Supply integer `minimum_gap_minutes` and a list of `posts` with unique `id`, `account`, IANA `zone` and ISO 8601 `when` including its offset. The output is chronologically sorted in UTC. Same-account consecutive posts less than the gap are flagged, including simultaneous posts even when the minimum is zero. The tool reads plans locally and makes no publishing calls.

## Use in Claude

Upload the individual skill ZIP in Claude under Customize → Skills. Enable the skill and ask it to perform the workflow described in SKILL.md. Running the bundled script requires a Claude environment with code execution.

Original implementation for Kinshu.ai. Runtime uses the Python standard library. The data and files stay local when the command is run locally.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "schedule": [
    {
      "id": "partner",
      "account": "partner",
      "utc": "2026-12-19T15:00:00+00:00"
    },
    {
      "id": "east",
      "account": "studio",
      "utc": "2026-12-19T15:00:00+00:00"
    },
    {
      "id": "west",
      "account": "studio",
      "utc": "2026-12-19T15:30:00+00:00"
    }
  ],
  "conflicts": [
    {
      "account": "studio",
      "earlier": "east",
      "later": "west",
      "gap_minutes": 30.0
    }
  ]
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
