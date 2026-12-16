from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def run(job, base):
    """Check spacing for planned posts across timezones."""
    gap = job["minimum_gap_minutes"]
    if type(gap) is not int or gap < 0 or not isinstance(job["posts"], list):
        raise ValueError("expected nonnegative integer minimum gap and a posts list")
    ids = set()
    schedule = []
    for post in job["posts"]:
        post_id = post["id"]
        account = post["account"]
        if any(not isinstance(value, str) or not value.strip() for value in (post_id, account)) or post_id in ids:
            raise ValueError("each post needs a unique ID and an account")
        local = datetime.fromisoformat(post["when"])
        zone = ZoneInfo(post["zone"])
        if local.utcoffset() is None:
            raise ValueError("post time must include an offset")
        actual = local.astimezone(zone)
        if actual.replace(tzinfo=None) != local.replace(tzinfo=None) or actual.utcoffset() != local.utcoffset():
            raise ValueError(f"clock or offset does not match {zone.key} for {post_id}")
        ids.add(post_id)
        schedule.append((local.astimezone(timezone.utc), account, post_id))
    schedule.sort()
    last = {}
    conflicts = []
    rows = []
    for instant, account, post_id in schedule:
        if account in last:
            previous, earlier = last[account]
            delta = (instant - previous).total_seconds() / 60
            if delta == 0 or delta < gap:
                conflicts.append({"account": account, "earlier": earlier, "later": post_id,
                                  "gap_minutes": delta})
        last[account] = instant, post_id
        rows.append({"id": post_id, "account": account, "utc": instant.isoformat()})
    return {"schedule": rows, "conflicts": conflicts}
