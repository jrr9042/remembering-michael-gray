"""Generate docs/gallery/index.html and docs/notes/index.html from the data below.

Usage:  python3 tools/build_pages.py

GALLERY rows are (photo number, x, y, width, height, caption): the tile's position in
pixels exactly as the Wix collage laid it out in a 1280px-wide window (top of collage = 0).
They are converted to percentages so the collage scales with the window.
"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

COLLAGE_W, COLLAGE_H = 1280, 2020

GALLERY = [
    (1, 0, 0, 296, 411, ""),
    (2, 301, 0, 337, 216, ""),
    (3, 301, 221, 337, 190, "Michael and Martha with Jacob and Melissa in Melissa's apartment in Denver."),
    (4, 643, 0, 379, 533, ""),
    (5, 1027, 0, 253, 338, ""),
    (6, 1027, 343, 253, 190, "Michael and his mom in Hawaii"),
    (7, 0, 416, 381, 508, "Michael and Jacob get ready before Jacob's wedding."),
    (8, 386, 416, 252, 335, "Michael and Jacob riding together on Camano Island"),
    (9, 386, 756, 252, 168, "Michael, Martha, Nini (Michael's mom), Jacob, and Melissa at Jacob and Melissa's wedding."),
    (10, 643, 538, 304, 236, ""),
    (11, 952, 538, 328, 236, "Having fun at the Exploratorium in SF!"),
    (12, 643, 779, 363, 234, ""),
    (13, 643, 1018, 363, 262, ""),
    (14, 1011, 779, 269, 501, "September 1992 at the top of Mt. Washington, NH"),
    (15, 0, 929, 378, 390, "With pups Chelsea & Coda (and Jane S.) September 1992."),
    (16, 383, 929, 255, 191, "With Orin, Steve and Dottie.  August 2018."),
    (17, 383, 1125, 255, 194, "Proud Papa brings his boy to his first tech conference. UNIX Expo - NYC 1992"),
    (18, 643, 1285, 316, 237, "Family! July 2010"),
    (19, 964, 1285, 316, 237, ""),
    (20, 0, 1324, 317, 211, ""),
    (21, 322, 1324, 316, 211, ""),
    (22, 643, 1527, 289, 193, ""),
    (23, 937, 1527, 343, 193, ""),
    (24, 0, 1540, 638, 480, "Mon fils, le suprême bricoleur"),
]

# Two columns, top to bottom, as on the original page. "" = blank line between paragraphs.
NOTES = [
    [
        ("Ann King", [
            "I met Michael in Alaska in the 1970's. He was so looking forward to going east and starting his own life! One day when he needed to borrow a car - his parents were using their cars so he was stranded, I said you can use mine. He jumped up and said \"Oh Ann I will be so careful thank you for trusting me\". Later in the day I got a call when he said \"Ann I am so sorry but I had an accident but I promise I will return the car In four or five days - just like new\" and he did. The accident was not his fault.. He was one of the nicest and kind human beings I have ever met and years later in Virginia I met dear Martha when they were both students and the came to help me hang my new",
            "Chandelier!",
            "Two very special people with rich memories which love will always keep alive.",
        ]),
        ("Maza baheru", [
            "My sincere condolences to Michae's family. May the love of family and friends help you through your grief. My thoughts and prayers are with you. May the lord bless his soul. Rest in eternal peace.",
        ]),
        ("David Roberts", [
            "This is a bit of \"inside baseball\" except that it's about bicycling, or in our language, just \"cycling,\" He was a member of a tight group of riders, which group called itself \"Goosebumps\" or Get Out Of Seattle Exhaust and Bicycle Under March's Partial Sunshine. My guess is that how he rode with us is about how he did everything in life.",
            "",
            "Michael was our fastest rider. The person he was forced him to make sure that was the case. He rode hard, much faster than I ever could. However, I was able to descend faster than he. He didn't like that. He said, \"I'm shorter than you and more musclular, my bike is as good as yours as is my position on my bike. How do you do it?\"",
            "",
            "I said, \"The only difference I can see is tires.\" So I told him the exact brand of my tires and how much pressure I ran. He changed to my tire brand and pressure. The next time we rode the same descent where I'd dropped him before, he dropped me. Problem solved.",
            "",
            "That was Michael.",
        ]),
        ("Wayne Clark", [
            "I had such a good time working with Michael! He was a contant source of comic relief and irreverance for all things \"establishment\"! Even when talking about home projects, we talked about shopping at \"blowes\" and \"Home Despot\". I miss having beers with him and talking about stuff!",
        ]),
    ],
    [
        ("Barry Briggs", [
            "I first met Michael around the same time as Steve, in the early nineties: the beginning of a long professional relationship and friendship. We worked together at (let's see) Lotus, Interleaf, BroadVision, and lastly at a small Pacific Northwest startup called Microsoft.",
            "",
            "Michael was one of the best engineers I've ever had the pleasure of knowing. Smart, clever, ingenious even, he could solve problems others shrunk from. And he was fearless about learning new technologies; and unlike other programming superstars, of which he was undeniably one, he approached tech with humility and humor and never (ever) ego.",
            "",
            "But his technical skills were not why everyone loved Michael. His outgoing, warm, and just plain fun personality made him a blast to work with and be around. And my gosh was the man funny! He was possessed, or blessed, with one of the quickest senses of humor ever. I can remember at Interleaf on days when I was completely stressed out walking into the room where Steve, Hugo, and Michael worked and within minutes breaking up. What a treat -- privilege, really -- to work with those three!",
            "",
            "I'm sorry I didn't get to see Michael as much as I would have like in his last years. But I will fondly remember him always; my deepest sympathies to Martha and Jacob.",
        ]),
        ("Nancy Sosnove", [
            "What I loved most about Michael was what a marvelous cook he was. I admired his other achievements, but his cooking was really amazing. The Greek feast he would prepare for friends was something we looked forward to every year, and I even got the amazing baklava recipe from him. He was so kind and friendly, and so competent in every way. We will miss him so much!",
        ]),
        ("Dennis Kirschbaum", [
            "This tribute is beautiful and exactly as I remember him. Martha has been a dear friend since I was 13 or so and I met Michael shortly after she did. From their freezing cold house on Lincoln St. in Arlington, Va. to their apartment in the Boston area where I celebrated with them New Years Day 1984 with roast lamb and red wine, their friendship has been a constant. A masterful cook, a cyclist, an automotive and software genius, Michael, in every memory I have of him, has a smile on his face and a laugh in his belly. A mensch of unfailing good humor, intelligence, and a very wry wit. He shared himself with generosity and those who knew him are richer for it.",
        ]),
        ("Steve Lyons", [
            "I first met Michael in 1994 when I went to work at Lotus. For the first 6 months, I was sure he either didn't like me, or at the very least, I annoyed the crap out of him. You see, both my brother and one of my good friends since high-school were named Michael / \"Mike\" - and every time I interacted with Michael, I called him Mike, to which he would always interject - \"MICHAEL\". Sometimes multiple times in one conversation!",
            "",
            "Years later, while were still at Lotus, a small team of us (led by Michael, Hugo and I ) had completed this project that the executives were extemely happy about. They sent this Senior VP down to meet with the team, and thank us for the hard work. This poor woman, was very professional and sincere, but kept saying, Hugo, Steve and \"Mike\" - as she was addressing the room. Michael would interrupt every single time, and correct her. \"MICHAEL\". We had all we could do to keep from falling on the floor laughing...",
        ]),
    ],
]


def page(title, body_page, main, extra=""):
    nav = [("../", "home", "Home"), ("../#life", "life", "Life"), ("../#donations", "donations", "Donations"),
           ("../gallery/", "gallery", "Gallery"), ("../notes/", "notes", "Notes")]
    nav_html = "\n".join(f'          <li><a href="{h}" data-nav="{k}">{t}</a></li>' for h, k, t in nav)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} | In Memory Of Michael</title>
  <meta name="robots" content="noindex">
  <meta property="og:title" content="{title} | In Memory of Michael Gray">
  <meta property="og:site_name" content="In Memory Of Michael">
  <link rel="icon" href="../favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Forum&family=Nunito+Sans:wght@300&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../css/site.css">
</head>
<body data-page="{body_page}">
  <header class="site-header">
    <div class="inner">
      <a class="site-title" href="../">In Memory of Michael Gray</a>
      <button class="menu-toggle" aria-label="Open navigation menu" aria-expanded="false"><span></span><span></span><span></span></button>
      <nav class="site-nav" aria-label="Site">
        <ul>
{nav_html}
        </ul>
      </nav>
    </div>
  </header>

  <main>
{main}
  </main>
{extra}
  <footer class="site-footer">
    <p>We will remember him always.</p>
    <p>© 2025 by Jacob Read. All rights reserved.</p>
  </footer>
  <script src="../js/site.js"></script>
</body>
</html>
"""


def pct(v, total):
    return f"{v / total * 100:.4f}%"


def build_gallery():
    tiles = []
    for n, x, y, w, h, cap in GALLERY:
        name = f"photo-{n:02d}"
        alt = html.escape(cap or "Photo of Michael", quote=True)
        style = f"left:{pct(x, COLLAGE_W)};top:{pct(y, COLLAGE_H)};width:{pct(w, COLLAGE_W)};height:{pct(h, COLLAGE_H)}"
        tiles.append(
            f'      <button class="tile" style="{style}" data-full="../images/{name}-2000.jpg" '
            f'data-caption="{html.escape(cap, quote=True)}" aria-label="{alt}">'
            f'<img src="../images/{name}-1200.jpg" alt="{alt}" loading="lazy"></button>'
        )
    main = '    <section class="gallery-wrap">\n      <div class="collage">\n' + "\n".join(tiles) + "\n      </div>\n    </section>"
    lightbox = """
  <div class="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer">
    <button class="lb-btn lb-close" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M3 3l18 18M21 3L3 21"/></svg></button>
    <button class="lb-btn lb-prev" aria-label="Previous photo"><svg viewBox="0 0 24 24"><path d="M15 3l-9 9 9 9"/></svg></button>
    <div class="lb-stage"><img alt=""></div>
    <button class="lb-btn lb-next" aria-label="Next photo"><svg viewBox="0 0 24 24"><path d="M9 3l9 9-9 9"/></svg></button>
    <p class="lb-caption"></p>
  </div>
"""
    out = DOCS / "gallery" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page("Gallery", "gallery", main, lightbox))


def build_notes():
    cols = []
    for col in NOTES:
        cards = []
        for name, paras in col:
            ps = "\n".join(
                '          <p class="gap"></p>' if not p else f"          <p>{html.escape(p, quote=False)}</p>"
                for p in paras
            )
            cards.append(f'        <article class="note">\n          <h2>{html.escape(name)}</h2>\n{ps}\n        </article>')
        cols.append('      <div class="notes-col">\n' + "\n".join(cards) + "\n      </div>")
    main = ('    <section class="notes-page">\n      <h1>Stories &amp; Notes</h1>\n      <div class="notes-grid">\n'
            + "\n".join(cols) + "\n      </div>\n    </section>")
    out = DOCS / "notes" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page("Notes", "notes", main))


if __name__ == "__main__":
    build_gallery()
    build_notes()
    print("built gallery/ and notes/")
