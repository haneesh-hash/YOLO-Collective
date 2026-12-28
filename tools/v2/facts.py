# One facts sheet for the whole site (plan item F1). exec'd by gen.py before any page is built.
# Change a number here and every page that reads it changes with it. Facts marked (owner) were confirmed by the owner;
# the rest are the figures already used on the three Dec 2026 journal posts and the road status page.
# Do not add a figure you have not checked. Open questions are listed in docs/growth-log.md.

# --- contact (owner) ---
PHONE_TXT = '+91 98161 52788'
PHONE_TEL = 'tel:+919816152788'
WA_NUMBER = '919816152788'
EMAIL = 'hello@theyolocollective.com'
IG_MAIN = 'https://www.instagram.com/the.yolo.collective'
IG_OUTDOORS = 'https://www.instagram.com/yolo.outdoors/'

# --- Jispa and the road (owner / journal posts / road status page) ---
JISPA_ALT = '3,200 m'
JISPA_GEO = (32.64, 77.18)          # same point as the footer and the road status page
MANALI_JISPA_KM = '92 km'
MANALI_JISPA_TIME = '3 to 4 hours'
MANALI_KEYLONG_KM = '71 km'
KEYLONG_JISPA_KM = '21 km'          # 71 + 21 = 92
ATAL_TUNNEL_KM = '9.02 km'
SHINKU_LA_M = '5,091 m'             # 16,703 ft
GUMBOK_M = '5,520 m'                # owner, 6 Dec 2026; base about 4,500 m
GUMBOK_FROM_JISPA_KM = '63 km'
BARALACHA_M = '4,890 m'
SURAJ_TAL_M = '4,880 m'             # owner, 10 Dec 2026; just below Baralacha La; was 4,950 m on two pages
DEEPAK_TAL_M = 'around 4,000 m'     # owner, 10 Dec 2026: keep it generic; was 4,270 m
# Owner, 28 Dec 2026: pumps at Tandi and Keylong are both reliable, none beyond Keylong; no e-pass is needed for Lahaul;
# on the Leh road Patseo comes before Deepak Tal.
ROHTANG_SEASON = 'about 15 May to 10 December'   # owner, 23 Dec 2026; snow can shift both ends
ROHTANG_WEEKLY = 'closed on Tuesdays'              # owner, 23 Dec 2026

# --- stays (owner) ---
OUTDOORS_CHECKIN = '1:00 PM'
OUTDOORS_CHECKOUT = '11:00 AM'
JISPA_CLOSED = 'mid-January to the end of February'

# Text corrections applied to the old page snapshots (src/main-pages) that some pages are still converted from.
# (old, new). Keep them exact; a figure that is not here is not touched.
FIXES = [
    ('Suraj Tal (4,950m)', 'Suraj Tal (' + SURAJ_TAL_M.replace(' ', '') + ')'),
    ('Suraj Tal is at 4,950m', 'Suraj Tal is at ' + SURAJ_TAL_M.replace(' ', '')),
    ('Suraj Tal at 4,950m', 'Suraj Tal at ' + SURAJ_TAL_M.replace(' ', '')),
    ('Suraj Tal &mdash; one of the highest lakes in India at 4,950m', 'Suraj Tal &mdash; one of the highest lakes in India at ' + SURAJ_TAL_M.replace(' ', '')),
    ('Suraj Tal — one of the highest lakes in India at 4,950m', 'Suraj Tal — one of the highest lakes in India at ' + SURAJ_TAL_M.replace(' ', '')),
    ('Drive to 4,950m on the Manali-Leh highway', 'Drive to ' + SURAJ_TAL_M.replace(' ', '') + ' on the Manali-Leh highway'),
    ('<span class="exp-fact__value">4,950m</span>', '<span class="exp-fact__value">' + SURAJ_TAL_M.replace(' ', '') + '</span>'),
    ('<p>4,950m. One of the highest lakes in India.', '<p>' + SURAJ_TAL_M.replace(' ', '') + '. One of the highest lakes in India.'),
    ('cold at 4,950m even in summer', 'cold at ' + SURAJ_TAL_M.replace(' ', '') + ' even in summer'),
    ('4,950m', SURAJ_TAL_M.replace(' ', '')),  # every remaining 4,950m on the site is Suraj Tal
    ('approximately 140 km from Manali', 'about ' + MANALI_JISPA_KM + ' from Manali'),
    ('Jispa is 140km from Manali', 'Jispa is ' + MANALI_JISPA_KM + ' from Manali'),
    ('Baralacha La (4,800 m)', 'Baralacha La (' + BARALACHA_M + ')'),
    ('5,100m', SHINKU_LA_M.replace(' ', '')),  # every 5,100 on the old pages is Shinku La
    ('5,100 metres', '5,091 metres'),
]
