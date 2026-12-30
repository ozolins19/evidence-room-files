"""Builds the case pages (case/<slug>/index.html), the case list (cases/index.html), sitemap.xml and robots.txt.

Run from the site folder:  python _build/cases.py
To add a case: add one entry to CASES (newest first), put its thumbnail in img/v/<video id>.webp, run this again.
Rules: only facts from the official record; someone not convicted is "charged" or "accused"; never name children.
"""
import html, json, os, re

SITE = "https://evidenceroomfiles.com"
YT = "https://www.youtube.com/@TheEvidenceRoomFiles-YTTV"
UPDATED = "2026-12-30"

CASES = [
 {
  "slug": "ocala-ajike-owens-shooting-susan-lorincz-2023",
  "vid": "cg-yb2Ufy4o", "len": "24:02",
  "title": "The Ajike Owens Shooting in Ocala, Florida: The Real Bodycam Behind Netflix's The Perfect Neighbor",
  "short": "The Real Bodycam Behind Netflix's The Perfect Neighbor",
  "meta": "Ocala, Florida, June 2, 2023: Susan Lorincz shot her neighbor Ajike Owens through a locked door. The bodycam, the 911 calls, the interview and the verdict, from the official record.",
  "facts": [("Date", "June 2, 2023"), ("Place", "Ocala, Marion County, Florida"), ("Agency", "Marion County Sheriff's Office"),
            ("Outcome", "Guilty of manslaughter with a firearm; sentenced to 25 years")],
  "story": [
   "On Friday night, June 2, 2023, Susan Lorincz, 58, called 911 about children she said were trespassing near her apartment on Southwest 108th Lane in Ocala, Florida. About two and a half minutes after that call ended, she called again. She had fired one shot through her own locked front door. On the other side stood her neighbor, Ajike \"AJ\" Owens, a mother of four. Ajike Owens died.",
   "The record goes back more than a year before that night. Marion County deputies had been called to the same neighbors again and again between February 2022 and April 2023, and their body cameras recorded those visits.",
   "Four days after the shooting, on June 6, 2023, detectives questioned Lorincz in an interview room. Our video goes through her account claim by claim and sets each claim next to the record: her phone's call log, the neighbors' cameras and statements, the detective's own test of the door, and the trial testimony about the door and the shot.",
  ],
  "status": "Susan Lorincz was arrested at the end of that interview. On August 16, 2024, a jury found her guilty of manslaughter with a firearm. On November 25, 2024, she was sentenced to 25 years in prison. Ajike Owens' children are not named or shown in our video.",
  "chapters": """0:00 Ocala, Florida - June 2, 2023
1:17 The calls before: February 2022 to April 2023
3:33 The door: her two 911 calls and the body camera
6:20 Four days: stand your ground
7:04 Her story vs the 911 log
12:14 Through the door: no peephole, the aim, the door test
16:17 Fear or anger: the skates, the tablet, the law
20:20 The charge: the arrest in the interview room
21:28 The verdict and the sentence""",
  "sources": ["Marion County Sheriff's Office: body-camera video of June 2, 2023, interview-room video of June 6, 2023, body-camera video of earlier calls (February 2022 to April 2023) and 911 audio",
              "Marion County Circuit Court: trial, verdict and sentencing (August and November 2024)",
              "Office of the State Attorney, Fifth Judicial Circuit: the charging decision, as reported",
              "News reports by WKMG News 6, WESH 2 News, FOX 35 Orlando, WCJB TV20 and ABC News"],
  "links": [],
 },
 {
  "slug": "racine-clayton-park-police-shooting-2023",
  "vid": "QYjb0BBDtbo", "len": "27:26",
  "title": "Racine, Wisconsin: The Clayton Park Police Shooting, Bodycam and Drone Video (May 2023)",
  "short": "The Moment Police Realized the Broken Arm Was a Trap",
  "meta": "Racine, Wisconsin, May 21-22, 2023: an armed man hid in the brush at Clayton Park after a traffic stop. Bodycam, squad and drone video, the 911 call and the district attorney's decision.",
  "facts": [("Date", "May 21-22, 2023"), ("Place", "Clayton Park, Racine, Wisconsin"), ("Agency", "Racine Police Department; investigated by the Wisconsin DOJ"),
            ("Outcome", "The district attorney ruled the use of force lawful; no charges")],
  "story": [
   "Just before midnight on May 21, 2023, a Racine police officer stopped a green Range Rover. The car was wanted after shots were fired at a woman in nearby Mount Pleasant about two hours earlier: after an argument at home, the driver had fired several shots toward his wife as she ran.",
   "At the stop on Howland Avenue, the driver ran into Clayton Park and hid in the tall grass. A police drone found his heat signature. For about sixteen minutes officers called to him over a squad car's loudspeaker. He told them he had a broken leg, a broken arm and no gun.",
   "Then a five-officer team with a ballistic shield moved in. After the shots, it was an hour and twenty minutes before anyone reached him. Our video sets the night against what the district attorney, the medical examiner and his own phone records later showed.",
  ],
  "status": "Timothy Burgess, 38, of Racine, died at the scene. No officer was hurt. A Glock pistol was found in his right hand. In July 2023 the Racine County District Attorney ruled that the officers' use of force was lawful, and no charges were filed.",
  "chapters": """0:00 Clayton Park, 12:29 AM, and the stop on Howland Avenue
1:49 The green Range Rover
3:41 Clayton Park
5:14 The brush
12:21 The shield
15:07 Ten feet
19:35 The wait
26:10 The letter""",
  "sources": ["Wisconsin Department of Justice, Division of Criminal Investigation, case file 23-4039: body-worn cameras, squad cameras, the police drone, radio, the 911 call, gas station cameras and neighbors' phone videos",
              "Racine County District Attorney Patricia J. Hanson, decision letter of July 21, 2023",
              "Wisconsin DOJ release of May 22, 2023",
              "News reports by TMJ4, FOX6, CBS 58 and WPR"],
  "links": [("The district attorney's decision letter (Racine County)", "https://racinecounty.com/home/showpublisheddocument/45497/638255400155770000")],
 },
 {
  "slug": "chicago-north-lawndale-foot-chase-shooting-2025",
  "vid": "oSNZfauHLWs", "len": "19:35",
  "title": "Chicago, North Lawndale: The Foot Chase That Ended in a Police Shooting, Bodycam (February 2025)",
  "short": "North Lawndale Foot Chase Turns Into a Shootout",
  "meta": "Chicago, February 2, 2025: a ladder call in North Lawndale became a six-minute foot chase and a police shooting. Bodycam, dashcam, 911 calls and radio released by COPA.",
  "facts": [("Date", "February 2, 2025"), ("Place", "North Lawndale, Chicago, Illinois"), ("Agency", "Chicago Police Department, 10th District; videos released by COPA"),
            ("Outcome", "The man died; COPA investigates whether policy was followed")],
  "story": [
   "On Sunday morning, February 2, 2025, a building owner in North Lawndale saw a man in a ski mask climbing a ladder at the back of his house, and called 911.",
   "Officers from the Tenth District found the man at the front of the building. He ran. For the next six minutes they chased him through back yards, gangways and alleys between Central Park Avenue, Millard and Lawndale, while the radio said he had a gun.",
   "Our video follows the whole morning from the released record: the officers' body cameras, police dashcams, a home security camera, a neighbor's phone video, two 911 calls and the police radio.",
  ],
  "status": "Kurt Kilbert, 28, died at Mount Sinai Hospital. The police reports list five officers who fired, 23 rounds in all. No officer was hit. About five weeks later, Chicago's Civilian Office of Police Accountability (COPA) released the videos. COPA investigates whether the shooting followed department policy. Kurt Kilbert was never charged with a crime.",
  "chapters": """0:00 He's got a firearm
0:41 The ladder
1:16 Get on the floor
2:54 The foot chase
5:26 Shots fired at the police (bodycam)
7:46 Still got the gun
11:15 Walking slowly
15:00 Twenty-three rounds
17:40 The files""",
  "sources": ["City of Chicago, Civilian Office of Police Accountability (COPA), video release, Log 2025-0000547: body-worn cameras, in-car cameras, a home security camera, a phone video, 911 calls, OEMC radio and the officers' reports"],
  "links": [("COPA case page, Log 2025-0000547", "https://www.chicagocopa.org/case/2025-0000547/")],
 },
 {
  "slug": "sacramento-44th-street-officers-ambushed-2022",
  "vid": "hHL7T3_4uoM", "len": "20:29",
  "title": "Sacramento, 44th Street: Four Officers Shot At, the Helicopter Hunt and the Verdict (April 2022)",
  "short": "He Shot at Four Sacramento Officers. The Bodycam Shows What Happened Next",
  "meta": "Sacramento, April 14, 2022: four officers in one patrol car were shot at on 44th Street. Bodycam, helicopter and drone video, 911 calls, and the October 2026 jury verdict.",
  "facts": [("Date", "April 14, 2022"), ("Place", "44th Street and 23rd Avenue, Sacramento, California"), ("Agency", "Sacramento Police Department"),
            ("Outcome", "Jose Borrego convicted of four attempted murders of peace officers (Oct. 2026)")],
  "story": [
   "At 6:42 in the evening on Thursday, April 14, 2022, four Sacramento police officers in one patrol car tried to stop a silver Nissan. It drove away. About a minute later the driver was waiting for them out of his car on 44th Street, with a gun.",
   "The police helicopter followed the Nissan across the county from 7:09 PM. At 7:16 PM the driver looked straight up at it; on the radio the crew said: \"He looked at us and stopped.\" He got back in the car. Drones later searched over the empty Nissan, and the evening ended at the Natoma light rail station, with a police dog.",
   "Our video puts the whole evening back on one clock: the patrol car and body cameras, a camera on a house, the helicopter, the drones, the police radio, and three 911 calls: two made before the shooting, and one from the driver's father during the arrest. The helicopter video has no sound, so the radio was placed on it by street names and landmarks.",
  ],
  "status": "One of the four officers had a minor injury to the face. On October 19, 2026, a Sacramento County jury convicted Jose Borrego of four counts of premeditated attempted murder of a peace officer, and of attempted murder for another shooting earlier the same day on 65th Street. Prosecutors said he fired sixteen times at the officers. Sentencing was set for November 6, 2026; we have not found a public report of the sentence.",
  "chapters": """0:00 The stop - Sacramento, April 14, 2022
1:43 Two calls
3:11 From above
4:43 He looks at the helicopter
6:07 Cosumnes River Boulevard
7:33 Under the trees
9:12 Lost on Highway 50
10:04 The empty car
11:32 Natoma station
15:26 The police dog
17:23 His father calls 911
18:24 Is this the same man?
19:11 Half past two""",
  "sources": ["Sacramento Police Department, case 22-105434: in-car, body-worn, helicopter, drone and third-party video, police radio and 911 recordings",
              "Sacramento County District Attorney's Office: verdict and charges, as announced",
              "News reports by The Sacramento Bee, Police1 and CBS Sacramento"],
  "links": [("Sacramento Police: the April 14, 2022 incident page", "https://www.cityofsacramento.gov/police/police-transparency/incidents-of-public-interest/officer-involved-shootings/april-14--2022")],
 },
 {
  "slug": "fargo-officers-ambushed-crash-scene-2023",
  "vid": "DhSWqCwW8Tg", "len": "19:25",
  "title": "Fargo, North Dakota: Three Officers Shot at a Crash Scene, the Bodycam (July 14, 2023)",
  "short": "He Shot Three Officers at a Crash Scene. The Bodycam Shows What Happened Next",
  "meta": "Fargo, North Dakota, July 14, 2023: officers working a minor crash on 25th Street South were ambushed. Bodycam and in-car video released by Fargo Police and the North Dakota Attorney General.",
  "facts": [("Date", "July 14, 2023"), ("Place", "25th Street South, Fargo, North Dakota"), ("Agency", "Fargo Police Department; reviewed by the North Dakota Attorney General"),
            ("Outcome", "Officer Jake Wallin was killed; the Attorney General ruled Officer Zach Robinson's use of deadly force justified")],
  "story": [
   "On the afternoon of July 14, 2023, four Fargo police officers were working a minor two-car crash on 25th Street South. In a small parking lot beside the scene, a man investigators say had circled the crash for fifteen minutes was waiting in a parked car.",
   "The officers were Zach Robinson, the trainee he was riding with, Jake Wallin, 23, and Andrew Dotas and Tyler Hawes. Our video shows what each camera recorded that afternoon, in the order it happened, using the body cameras and in-car camera released by the Fargo Police Department and the North Dakota Attorney General.",
   "It then turns to what investigators found in the car and to the Attorney General's briefings of July 19 and August 17, 2023. Everything about the gunman's plans is told as investigators describe it.",
  ],
  "status": "Officer Jake Wallin, 23, was killed. Two other officers and a bystander were wounded. Officer Zach Robinson shot the gunman, who died. On July 19, 2023, North Dakota Attorney General Drew Wrigley ruled that Officer Robinson's use of deadly force was justified.",
  "chapters": """0:00 Shots fired at a crash scene
1:32 The fender bender on 25th Street South
5:02 The silver car in the lot - three cameras, one moment
8:57 75 feet - Officer Robinson's body camera
13:54 What investigators found in the car
16:16 Officer Jake Wallin, the wounded officers and the official finding""",
  "sources": ["Fargo Police Department video release of the July 14, 2023 incident: body cameras and in-car camera",
              "North Dakota Attorney General Drew Wrigley: briefings of July 19 and August 17, 2023, with Bureau of Criminal Investigation evidence photos",
              "Fargo Police Department interview with Officer Zach Robinson (October 2023)",
              "News reports by KARE 11, WCCO, FOX 9, ABC News, WDAY / InForum, KFGO, Valley News Live, the Associated Press, the Star Tribune and MPR News"],
  "links": [],
 },
 {
  "slug": "san-jose-sergeant-shot-corvette-chase-2026",
  "vid": "rrTjNzPebOE", "len": "19:42",
  "title": "San Jose: A Stolen Corvette, Three Gun Battles and a Sergeant Shot, the Bodycam (January 2026)",
  "short": "He Shot a Police Sergeant in the Head. The Bodycam Shows What Happened Next",
  "meta": "San Jose, January 21, 2026: a carjacked Corvette, a 45-mile chase to Hollister and back, three gun battles and a sergeant shot. Bodycam, helicopter, 911 and radio released by San Jose Police.",
  "facts": [("Date", "January 21, 2026"), ("Place", "San Jose and Hollister, California"), ("Agency", "San Jose Police Department, with Hollister Police and the San Benito County Sheriff's Office"),
            ("Outcome", "The driver died; Sgt. Gerardo Silva survived; reviews by two district attorneys pending")],
  "story": [
   "On January 21, 2026, a man stole a green Corvette at gunpoint in San Jose, California. Less than two hours later, after a 45-mile chase to Hollister and back and three gun battles with police, it ended at the corner of Julian and Notre Dame in downtown San Jose, in broad daylight.",
   "Our video tells it through the people who were there: the 911 call, the police radio, the San Jose police helicopter, Air 3, nine officers' body cameras, the witnesses in Hollister and San Jose, and the police chief.",
  ],
  "status": "Mohamed Husien, 30, of Davis, California, died at the scene. San Jose Police Sgt. Gerardo Silva was shot in the hand and the head and left the hospital the next day. As of November 2026, the Santa Clara County District Attorney's review of the San Jose shooting and the Monterey County District Attorney's review of the Hollister shootings had not been made public. An alleged accomplice, Edward Macias, was charged with robbery and carjacking and has not been convicted. Husien's family says he was in a mental-health crisis.",
  "chapters": """0:00 "Shots fired, shots fired"
1:19 The Corvette
3:41 Air Three
6:27 North
8:07 Julian and Notre Dame
12:50 The dogs
16:25 The tapes""",
  "sources": ["San Jose Police Department: critical incident briefing (body-worn cameras, Air 3 helicopter, 911 call and radio) and press conference, Chief Paul Joseph",
              "Hollister Police Department and San Benito County Sheriff's Office: public statements",
              "News reports by KTVU FOX 2, KPIX CBS News Bay Area, ABC7 News Bay Area, KRON4, NBC Bay Area, KCRA 3, KSBW, KQED, the San Francisco Chronicle, the Mercury News and Police1"],
  "links": [],
 },
]

e = html.escape


def secs(t):
    p = [int(x) for x in t.split(":")]
    return p[0] * 60 + p[1] if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]


def head(title, desc, url, img, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#101b30">
<link rel="icon" href="/img/stamp.png">
<link rel="preload" href="/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/home.css?v=202612301700">
{extra}</head>
<body>

<header class="top">
  <a class="brand" href="/"><img src="/img/stamp.png" alt="" width="48" height="48"><span>The Evidence Room Files</span></a>
  <nav aria-label="Main">
    <a href="/">Home</a>
    <a href="/cases/">Case files</a>
    <a href="/#shop">Shop</a>
    <a class="yt" href="{YT}" rel="noopener">YouTube</a>
  </nav>
</header>
"""


SIGNUP = """<section class="signup" hidden>
  <div class="wrap signup-grid">
    <div>
      <h2>Get the next case by email</h2>
      <p>One short email a week with the newest case. Free. Unsubscribe with one click.</p>
    </div>
    <form>
      <label>Your email<input name="email" type="email" autocomplete="email" maxlength="150" required></label>
      <button class="btn" type="submit">Send me the next case</button>
      <p class="state" role="status" aria-live="polite"></p>
      <p class="fine">We use your address only for this email. Sign-ups are handled by MailerLite.</p>
    </form>
  </div>
</section>
"""

FOOT = f"""
<footer>
  <div class="wrap">
    <p class="fnav"><a href="/">Home</a><a href="/cases/">Case files</a><a href="/#shop">Shop</a><a href="{YT}" rel="noopener">YouTube</a><a href="https://www.facebook.com/evidenceroomfiles" rel="noopener">Facebook</a></p>
    <p>&copy; 2026 The Evidence Room Files. Our case files are told from public records: released video, 911 calls, radio, reports and court records. A person who has not been convicted is only charged or accused.</p>
    <p>This page uses no cookies and does not track you. A video loads from YouTube only when you press play.</p>
  </div>
</footer>
<script src="/case.js?v=202612301500"></script>
<script src="/signup.js?v=202612301800"></script>
</body>
</html>
"""


def case_page(c, others):
    url = f"{SITE}/case/{c['slug']}/"
    img = f"{SITE}/img/v/{c['vid']}.webp"
    watch = f"https://www.youtube.com/watch?v={c['vid']}"
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": c["title"], "description": c["meta"],
          "image": img, "dateModified": UPDATED, "mainEntityOfPage": url,
          "author": {"@type": "Organization", "name": "The Evidence Room Files", "url": SITE},
          "publisher": {"@type": "Organization", "name": "The Evidence Room Files", "logo": {"@type": "ImageObject", "url": f"{SITE}/img/stamp.png"}}}
    out = [head(c["title"] + " | The Evidence Room Files", c["meta"], url, img,
                f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')]
    out.append('<main class="case">\n<div class="wrap narrowish">\n')
    out.append('<p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/cases/">Case files</a></p>\n')
    out.append(f'<h1>{e(c["title"])}</h1>\n')
    out.append('<dl class="facts">' + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in c["facts"]) + "</dl>\n")
    out.append(f'''<div class="player" data-vid="{c['vid']}">
  <button type="button" class="poster" aria-label="Play the video: {e(c['short'])}">
    <img src="/img/v/{c['vid']}.webp" alt="" width="960" height="540"><b class="playbig" aria-hidden="true"></b><i class="len">{c['len']}</i>
  </button>
</div>
<p class="watch"><a class="btn" href="{watch}" rel="noopener">Watch on YouTube</a> <a class="btn ghost" href="{YT}?sub_confirmation=1" rel="noopener">Subscribe free</a> <span>The full case, {c['len']}, free.</span></p>
''')
    out.append("<h2>What happened</h2>\n" + "".join(f"<p>{e(p)}</p>\n" for p in c["story"]))
    out.append("<h2>Where the case stands</h2>\n" + f"<p>{e(c['status'])}</p>\n")
    out.append("<h2>In the video, minute by minute</h2>\n<ol class=\"chapters\">\n")
    for line in c["chapters"].strip().splitlines():
        t, name = line.split(" ", 1)
        out.append(f'<li><a href="{watch}&amp;t={secs(t)}s" rel="noopener"><time>{t}</time><span>{e(name)}</span></a></li>\n')
    out.append("</ol>\n")
    out.append("<h2>Sources</h2>\n<ul class=\"sources\">\n" + "".join(f"<li>{e(s)}</li>\n" for s in c["sources"]))
    out += [f'<li><a href="{u}" rel="noopener">{e(n)}</a></li>\n' for n, u in c["links"]]
    out.append("</ul>\n")
    out.append('''<aside class="plug">
  <img src="/img/book.jpg" alt="Book cover: Officers Under Fire" loading="lazy" width="150">
  <div>
    <h3>Read five more real cases</h3>
    <p><b>Officers Under Fire</b>: five real American police cases in large print, rebuilt from body cameras, 911 calls and court records.</p>
    <a class="btn ghost dark" href="/case-001/#book">See the book, $10</a>
  </div>
</aside>
''')
    out.append('<h2>More case files</h2>\n<ul class="grid small">\n')
    for o in others:
        out.append(f'<li><a href="/case/{o["slug"]}/"><span class="thumb"><img src="/img/v/{o["vid"]}.webp" alt="" loading="lazy" width="960" height="540"></span><strong>{e(o["short"])}</strong></a></li>\n')
    out.append("</ul>\n</div>\n</main>\n")
    out.append(SIGNUP)
    out.append(FOOT)
    return "".join(out)


def list_page():
    url = f"{SITE}/cases/"
    t = "Case files: real police shootings from the official record | The Evidence Room Files"
    d = "Every case told from released bodycam, 911 calls, dispatch radio and court records: what happened, where the case stands, and the sources."
    out = [head(t, d, url, f"{SITE}/img/share.jpg"), '<main class="case">\n<div class="wrap">\n']
    out.append('<p class="crumbs"><a href="/">Home</a> &rsaquo; Case files</p>\n<h1>Case files</h1>\n')
    out.append('<p class="lead">Each case file sums up one real case from the official record: what happened, where the case stands, and where the record comes from. The full story is in the video.</p>\n')
    out.append('<ul class="grid">\n')
    for c in CASES:
        place = dict(c["facts"])["Place"]
        out.append(f'<li><a href="/case/{c["slug"]}/"><span class="thumb"><img src="/img/v/{c["vid"]}.webp" alt="" loading="lazy" width="960" height="540"><i class="len">{c["len"]}</i></span><strong>{e(c["short"])}</strong><span class="sub">{e(place)} &middot; {e(dict(c["facts"])["Date"])}</span></a></li>\n')
    out.append("</ul>\n</div>\n</main>\n" + SIGNUP + FOOT)
    return "".join(out)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for c in CASES:
        others = [o for o in CASES if o is not c][:3]
        d = os.path.join(root, "case", c["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(case_page(c, others))
    os.makedirs(os.path.join(root, "cases"), exist_ok=True)
    open(os.path.join(root, "cases", "index.html"), "w", encoding="utf-8", newline="\n").write(list_page())
    urls = ["/", "/cases/", "/case-001/"] + [f"/case/{c['slug']}/" for c in CASES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)
    open(os.path.join(root, "robots.txt"), "w", encoding="utf-8", newline="\n").write(
        f"User-agent: *\nDisallow: /_build/\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(CASES), "case pages")


main()
