# Atal Tunnel road status: how to update it

Page: https://theyolocollective.com/atal-tunnel-road-status.html
Data: data/road-status.json (the page reads it in the browser, and the build bakes it into the HTML for Google).

## The short way (ask Claude)

Send Claude Code a message like:

> Road update: manali open, solang to tunnel 4x4 (fresh snow), tunnel open, sissu open, jispa open, jispa to darcha open, shinku closed, leh closed, rohtang closed, spiti closed. note: Snow cleared at the south portal by 10 am.

Staff template to copy into WhatsApp (they fill in the word after each road):

```
Road update
manali open
solang to tunnel open
tunnel open
sissu open
jispa open
jispa to darcha open
shinku closed
leh closed
rohtang closed
spiti closed
note:
```

Claude runs the steps below in a fresh worktree off origin/main, shows you the result and asks "Push live?" before pushing.

## The steps

1. `python3 tools/road_status.py "<message>"` (from the repo root). Each comma or new line is one road.
   - Roads (what to type): `manali` (Manali to Solang), `solang to tunnel`, `tunnel`, `sissu` or `keylong` (Sissu to Keylong), `jispa` (Keylong to Jispa), `jispa to darcha`, `shinku`, `leh`, `rohtang`, `spiti`.
   - Status: open, 4x4, closed, unknown. Text in (brackets) is the note for that road. `note: ...` at the end is the line at the top of the board.
   - "all open" sets every road. Roads you do not mention keep their last status. A new update without `note:` clears the old note.
   - `--hours 46` when staff confirm the status holds longer (here: until tomorrow 11:59 pm for an update sent at 2 am). Default 12; every update resets it.
   - `--time 09:40` if the update is from earlier today; `--source "Lahaul and Spiti Police"` if you copied it from them (default: "YOLO team in Manali and Jispa").
   - If a part cannot be read, nothing is saved and it says which part.
2. `PROD=1 python3 tools/v2/gen.py`
3. Commit `data/road-status.json` and `atal-tunnel-road-status.html` only, then push to main (same push rules as docs/weekly-runs.md).

## Rules

- Only post what the team has confirmed or what the police or district administration posted. Never guess "open".
- A road marked closed with a note containing "season" (e.g. `leh closed (Closed for the rest of the season)`) stays shown as closed even when the board goes stale. Every other status expires. Reopen it with a normal update in spring.
- After 12 hours without an update the page shows "Not confirmed in the last 12 hours" by itself (`fresh_hours` in the JSON). So on bad-weather days, update morning and evening.
- Weather is automatic (Open-Meteo, refreshed every 15 minutes in the visitor's browser). Nothing to update.
- Open-Meteo's free API is for non-commercial use. If traffic grows a lot, look at their paid plan or switch the URL in tools/v2/p_96road.py.
