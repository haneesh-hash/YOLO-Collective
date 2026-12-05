#!/usr/bin/env python3
"""Update data/road-status.json from a short message, like the one staff send on WhatsApp.

  python3 tools/road_status.py "tunnel open, solang to tunnel 4x4, rohtang closed, shinku closed (snow on top), note: fresh snow last night"
  python3 tools/road_status.py "all open"
  python3 tools/road_status.py --time "09:40" --source "Lahaul and Spiti Police" "tunnel open"
  python3 tools/road_status.py --show

Each comma, semicolon or new line is one road. Words for the status: open / clear, 4x4 / 4wd, closed / blocked / shut,
unknown / not sure. Text in brackets becomes that road's note. "note: ..." sets the line shown at the top of the board.
Roads you do not mention keep their last status. Then rebuild: PROD=1 python3 tools/v2/gen.py (see docs/road-status.md).
"""
import json, os, re, sys, argparse
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE = os.path.join(ROOT, 'data', 'road-status.json')
IST = timezone(timedelta(hours=5, minutes=30))

# Words people use for each stretch. Longer, more specific names are checked first.
ALIASES = [
    ('rohtang', ['rohtang']),
    ('kunzum', ['kunzum', 'losar', 'spiti', 'gramphu to losar']),
    ('darcha-shinku', ['shinku la', 'shinkula', 'shinku', 'zanskar', 'darcha to shinku']),
    ('darcha-sarchu', ['sarchu', 'baralacha', 'leh', 'darcha to sarchu']),
    ('solang-south', ['solang to tunnel', 'solang to south portal', 'solang-tunnel', 'solang tunnel', 'dhundi', 'south portal', 'solang to atal']),
    ('jispa-darcha', ['jispa to darcha', 'jispa darcha', 'darcha road', 'darcha']),
    ('keylong-jispa', ['keylong to jispa', 'keylong jispa', 'to jispa', 'jispa']),
    ('north-keylong', ['north portal to keylong', 'north portal', 'sissu', 'tandi', 'tunnel to keylong', 'keylong']),
    ('manali-solang', ['manali to solang', 'solang', 'palchan', 'manali']),
    ('tunnel', ['atal tunnel', 'tunnel', 'atal']),
]
STATUS = [('4x4', r'4\s*x\s*4|4\s*\*\s*4|4wd|four by four|only 4|4x4 only'),
          ('closed', r'\bclos\w*|\bblock\w*|\bshut\b|\bnot open\b|\bno entry\b'),
          ('unknown', r'\bunknown\b|\bnot sure\b|\bnot confirmed\b|\bno info\b'),
          ('open', r'\bopen\w*|\bclear\w*|\bfine\b|\bok\b|\ball vehicles\b')]


def status_of(text):
    for s, rx in STATUS:
        if re.search(rx, text):
            return s
    return None


def seg_of(text):
    for sid, words in ALIASES:
        for w in words:
            if re.search(r'\b' + re.escape(w) + r'\b', text):
                return sid
    return None


def parse(msg, data):
    changes, problems = [], []
    msg = re.sub(r'^\s*road\s*(update|status)\s*[:\-]?', '', msg, flags=re.I)
    msg = re.sub(r'note\s*[:\-]\s*$', '', msg, flags=re.I)  # empty "note:" line from the template
    m = re.search(r'note\s*[:\-]\s*(.+)$', msg, re.I | re.S)
    if m:
        data['note'] = m.group(1).strip().rstrip('.') + '.'
        msg = msg[:m.start()]
    for part in re.split(r'[,;\n]+', msg):
        raw = part.strip()
        if not raw:
            continue
        note = ''
        nm = re.search(r'\(([^)]*)\)', raw)
        if nm:
            note = nm.group(1).strip()
            raw = (raw[:nm.start()] + raw[nm.end():]).strip()
        low = raw.lower()
        st = status_of(low)
        if re.match(r'^(all|everything)\b', low) and st:
            for sid in data['segments']:
                data['segments'][sid] = {'status': st, 'note': ''}
            changes.append(f'every road -> {st}')
            continue
        sid = seg_of(low)
        if not sid or not st:
            problems.append(raw)
            continue
        data['segments'][sid] = {'status': st, 'note': note}
        changes.append(f'{sid} -> {st}' + (f' ({note})' if note else ''))
    return changes, problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('message', nargs='?', default='')
    ap.add_argument('--time', help='HH:MM IST today, or a full ISO time. Default: now.')
    ap.add_argument('--source', help='Where the update came from. Default: "YOLO team in Manali and Jispa".')
    ap.add_argument('--hours', type=int, default=12, help='How many hours this update stays confirmed on the page. Default 12; use more when staff confirm it holds, e.g. 46 for "till tomorrow night".')
    ap.add_argument('--show', action='store_true', help='Print the current status and exit.')
    a = ap.parse_args()
    data = json.load(open(FILE))
    if a.show or not a.message:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return
    data['note'] = ''  # a new update without a note clears yesterday's note
    changes, problems = parse(a.message, data)
    if problems:
        print('Could not read these parts, nothing was saved:', *[f'  - {p}' for p in problems], sep='\n')
        print('Use a road name (manali, solang to tunnel, tunnel, sissu, jispa, jispa to darcha, shinku, leh, rohtang, spiti) and a status (open, 4x4, closed, unknown).')
        sys.exit(1)
    now = datetime.now(IST)
    if a.time:
        if re.fullmatch(r'\d{1,2}:\d{2}', a.time):
            h, mi = map(int, a.time.split(':'))
            now = now.replace(hour=h, minute=mi, second=0, microsecond=0)
        else:
            now = datetime.fromisoformat(a.time).astimezone(IST)
    data['updated'] = now.replace(microsecond=0).isoformat()
    data['source'] = a.source or 'YOLO team in Manali and Jispa'
    data['fresh_hours'] = a.hours
    with open(FILE, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write('\n')
    sm = os.path.join(ROOT, 'sitemap.xml')
    s = open(sm).read()
    s2 = re.sub(r'(atal-tunnel-road-status\.html</loc>\s*<lastmod>)[^<]*', lambda m: m.group(1) + now.strftime('%Y-%m-%d'), s)
    if s2 != s:
        open(sm, 'w').write(s2)
    print('Saved', data['updated'])
    for c in changes:
        print('  ', c)
    if data.get('note'):
        print('   note:', data['note'])


if __name__ == '__main__':
    main()
