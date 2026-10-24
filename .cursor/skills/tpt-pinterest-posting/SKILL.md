---
name: tpt-pinterest-posting
description: >-
  Fill Pinterest pin-queue tpt_url values by signing into Teachers Pay Teachers,
  generating a trackable link in the seller URL Builder, and writing that URL
  into ~/tpt_pinterest/queue/week-NN.md. Use when posting pins, filling tpt_url,
  creating TPT trackable or UTM links, or running the Pinterest posting workflow.
---

# Pinterest posting — TPT trackable links

`post_queue.py` posts a pin only when `tpt_url` is an `https://www.teacherspayteachers.com/` link. Generate that link in the seller URL Builder, then write it into the queue file. Do not invent the link by appending query parameters. Do not use the student GitHub Pages URL or an `/itemsOnlineResource/edit/` URL.

Source and campaign are always `pins` and `pins`.

## Sign in

Use the listing-publish Chrome at `http://127.0.0.1:9222`. The Cursor browser is a different profile and is not signed into TPT.

If nothing is listening on port 9222:

```bash
cd ~/tpt_listing_publish && .venv/bin/python publish_listing.py start-chrome-cdp
```

Open `https://www.teacherspayteachers.com/Dashboard/Url-Builder`.

The session is signed in when `#productUrl`, `#source`, and `#campaignName` are on the page. If the page is a login form, sign in from `~/.config/tpt_pinterest/tpt_login.json` (mode 600, never commit it, never paste the password into chat):

```bash
~/tpt_listing_publish/.venv/bin/python ~/tpt_pinterest/tpt_login.py
```

If that file is missing, stop and ask the human to copy `~/tpt_pinterest/tpt_login.example.json` there and fill it in on disk. If TPT shows a captcha, a two-factor prompt, or the login form stays up, stop and ask the human to finish that step in the Chrome window.

## One pin per day

Create one pin per calendar day. If any queue file already has a row with `posted_on` equal to today, stop. Do not generate another TPT link and do not run a second post.

Pick the first row in the current `queue/week-NN.md` with an empty `pin_url`. Generate a TPT link only when that row's `tpt_url` is still empty.

## Generate the link

For that one pin:

1. Read the inputs named `utmUrl-0`, `utmUrl-1`, … under **Links generated in the previous 48 hours**. If one already points at this product and contains `utm_source=pins&utm_campaign=pins`, use that value.
2. Otherwise click **Select product**. In **Store Resources**, search the pin `title` (or the `## Title` in that product's `output/TPT_Listing_Copy.md`). Choose the matching resource and click **Apply**. `#productUrl` must be a `/Product/` or store URL.
3. Set `#source` to `pins` and `#campaignName` to `pins`.
4. Click **Generate**.
5. Read the new value from `utmUrl-0`. It looks like `https://www.teacherspayteachers.com/Product/<slug>-<id>?utm_source=pins&utm_campaign=pins`.

If the resource is not in the picker, it is not live. Leave `tpt_url` empty and report that pin id.

## Write the queue

From `~/tpt_pinterest`, update the file with `queue_io`. Do not hand-edit the yaml fence.

```python
from pathlib import Path
from queue_io import dump_queue, load_queue

path = Path("queue/week-01.md")
pre, pins, post = load_queue(path)
for row in pins:
    if row["id"] == "<pin-id>" and not (row.get("tpt_url") or "").strip():
        row["tpt_url"] = "<generated url>"
dump_queue(path, pre, pins, post)
```

Leave `pin_url` unchanged. Do not replace a `tpt_url` that is already set.

Post that one pin after its link is in the file:

```bash
python3 ~/tpt_pinterest/post_queue.py --dry-run queue/week-NN.md
python3 ~/tpt_pinterest/post_queue.py queue/week-NN.md
```

The script writes `pin_url` and `posted_on`, then stops. A second run on the same day prints `Already created a pin` and does not create another. It also skips an empty `tpt_url` and a row that already has `pin_url`.
