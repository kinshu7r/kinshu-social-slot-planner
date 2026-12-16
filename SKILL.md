---
name: kinshu-social-slot-planner
description: "Convert planned social posts to a common timeline and find account collisions. Use for cross-timezone campaign calendars or scheduling handoffs."
---

# Social Slot Planner

1. Ask for the target accounts, named timezones, scheduled local times with offsets, and minimum same-account gap.
2. Use example.json and run `python3 scripts/run.py input.json`. For a repeated local hour at a daylight-saving transition, obtain the intended UTC offset. Flag nonexistent local times for correction.
3. Show collisions alongside the original local times. Suggest alternative times only within user-provided posting windows.
4. Return the reviewed schedule for approval. Keep actual publishing outside this workflow.
