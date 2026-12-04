"""Builds the four case study pages from one template. Run: python3 work/build.py"""
import html, pathlib
from PIL import Image

def dims(src):
    w, h = Image.open(HERE.parent / "media" / src).size
    return f' width="{w}" height="{h}"'


HERE = pathlib.Path(__file__).parent
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&display=swap" rel="stylesheet">'
ICON = "data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 40 40%27%3E%3Cpath d=%27M20 3c9 0 17 6 17 16s-6 18-17 18S3 30 3 20 11 3 20 3z%27 fill=%27%232b3dff%27/%3E%3Ccircle cx=%2715%27 cy=%2718%27 r=%273.4%27 fill=%27white%27/%3E%3Ccircle cx=%2725%27 cy=%2718%27 r=%273.4%27 fill=%27white%27/%3E%3C/svg%3E"
M = "../media/"


def browser(src, alt, url):
    return (f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{url}</span></div>'
            f'<img src="{M}{src}"{dims(src)} alt="{html.escape(alt)}" loading="lazy"></div>')


def media(f):
    if f.get("video"):
        return f'<video src="{M}{f["video"]}" poster="{M}{f["poster"]}" muted loop playsinline autoplay preload="metadata" aria-label="{html.escape(f["alt"])}"></video>'
    if f.get("url"):
        return browser(f["img"], f["alt"], f["url"])
    return f'<img src="{M}{f["img"]}"{dims(f["img"])} alt="{html.escape(f["alt"])}" loading="lazy">'


def fig(f):
    if f.get("pair"):
        inner = '<div class="pair">' + "".join(
            f'<div class="panel{" inset" if g.get("inset") else ""}">{media(g)}</div>' for g in f["pair"]) + "</div>"
    else:
        inner = f'<div class="panel{" inset" if f.get("inset") else ""}">{media(f)}</div>'
    return f'<figure class="fig">{inner}<figcaption>{f["cap"]}</figcaption></figure>'


def section(s):
    out = [f'<section class="sec"><p class="lab"><span>{s["lab"]}</span></p><div class="body"><h2>{s["h"]}</h2>']
    for b in s["body"]:
        out.append(b)
    out.append("</div></section>")
    for f in s.get("figs", []):
        out.append(fig(f))
    return "".join(out)


def decisions(items):
    return '<div class="dec">' + "".join(
        f'<h3>{h}</h3><p>{p}' + (f' {w}' if w else "") + "</p>" for h, p, w in items) + "</div>"


def page(p, nxt):
    meta = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["meta"])
    glance = "".join(f"<div><h2>{k}</h2><p>{v}</p></div>" for k, v in p["glance"])
    hero = p["hero"]
    if hero.get("url"):
        hero_html = f'<div class="hero framed">{browser(hero["img"], hero["alt"], hero["url"])}</div>'
    else:
        hero_html = f'<div class="hero"><video src="{M}{hero["video"]}" poster="{M}{hero["poster"]}" muted loop playsinline autoplay preload="auto" aria-label="{html.escape(hero["alt"])}"></video></div>'
    links = "".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in p["links"])
    secs = "".join(section(s) for s in p["sections"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light only">
<title>{p["name"]} | Vivian Oh</title>
<meta name="description" content="{html.escape(p["lead"])}">
<link rel="icon" href="{ICON}">
{FONT}
<link rel="stylesheet" href="case.css">
<style>:root{{--pc:{p["color"]}}}</style>
</head>
<body>
<nav><div class="wrap"><a class="back" href="../index.html"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>Vivian Oh</a>
<ul><li><a href="../index.html#work">Work</a></li><li><a href="../index.html#growth">Growth</a></li><li><a href="../index.html#about">About</a></li><li><a href="../index.html#contact">Contact</a></li></ul></div></nav>
<main class="wrap">
<header class="head">
<p class="kind">{p["kind"]}</p>
<h1>{p["name"]}</h1>
<p class="lead">{p["lead"]}</p>
<dl class="meta">{meta}</dl>
</header>
{hero_html}
<div class="glance">{glance}</div>
{secs}
<section class="sec"><p class="lab"><span>Links</span></p><div class="body"><div class="lk">{links}</div></div></section>

</main>
<footer><div class="wrap"><a class="back2" href="../index.html">Back to all work</a><span>© 2026 Vivian Oh</span></div></footer>
<div class="bdot" id="bdot" aria-hidden="true"><svg viewBox="-30 -30 60 60"><path id="bdP"/></svg></div>
<script src="case.js"></script>
</body>
</html>
"""


def insight(t):
    return f'<div class="ki"><p class="kl">Key insight</p><p>{t}</p></div>'


def hmw(t):
    return f'<p class="q">{t}</p>'


P = []

P.append(dict(
    slug="contract-manager", name="Contract Manager", color="#ECE6DC", cover="cm-cover.mp4",
    kind="Senior capstone for a client, Solutions Architecture, 2025–26",
    lead="A school-building firm was retyping the same project data into three spreadsheets. We turned them into one table that checks itself.",
    meta=[("My role", "Design and front end"), ("Team", "Liam Strauser<br>Martina Lipczyk"), ("Timeline", "Sep 2025 to June 2026"),
          ("Tools", "React, Express, PostgreSQL, Gemini, AWS")],
    hero=dict(video="contract-manager.mp4", poster="contract-manager.jpg",
              alt="A facilities report PDF is dropped in, AI extracts five projects into the pre-referendum table, and approved projects are sent to post-referendum tracking"),
    glance=[("Problem", "Every school project was copied by hand across three spreadsheets, and nothing caught a wrong value or a broken formula."),
            ("Solution", "One standard table that carries a project from audit to voter approval, with AI that drafts rows from audit PDFs for staff to approve."),
            ("Outcome", "Live on AWS. A trial with the firm's staff comes next, before we hand it over.")],
    sections=[
        dict(lab="Overview", h="A small firm with big projects", body=[
            "<p>Solutions Architecture designs public schools, municipal buildings and community centers. Its Principal runs large public projects and still works hands-on in the drawings and the spreadsheets.</p>",
            "<p>For our senior capstone, Liam, Martina and I became the firm's software team. Too much of the Principal's week went to correcting mistakes, so we gave ourselves one goal: he should never have to fix the same kind of error twice.</p>"]),
        dict(lab="My part", h="Design and front end", body=[
            "<p>I did a lot of the design and the front end. That meant turning years of the firm's spreadsheets into one table its staff would recognize, then building it in React: the pre-referendum table, the handoff to post-referendum tracking and the budget view you'll see below.</p>",
            "<p>Doing both meant every design decision had to hold up in working code, not just in a mockup.</p>"]),
        dict(lab="The problem", h="Three files that had to agree", body=[
            "<p>Every project moves through three stages, and each one lived in its own file: a stack of facilities audit PDFs, a pre-referendum spreadsheet listing every possible project and its cost, and a post-referendum spreadsheet tracking the projects voters approve.</p>",
            "<p>Audit details were typed in by hand, then retyped from one sheet to the next. Nothing stopped a wrong value or a broken formula, and every district's sheet looked a little different.</p>",
            insight("The mistakes weren't carelessness. The process gave them three chances to happen and nowhere to get caught. Fixing it meant removing the retyping, not asking people to be more careful."),
            hmw("How might we make the numbers get typed once, and checked every time after that?")]),
        dict(lab="The solution", h="One table, three stages", body=[
            "<p>Instead of three files that had to stay in sync, a project now lives in one place from start to finish. The table is built from years of the firm's own spreadsheets, so it looks familiar, but cells only accept the right type of data and formulas stay the same in every district.</p>",
            "<p>When voters approve a set of projects, one button carries them into post-referendum tracking. Nothing gets retyped.</p>"],
             figs=[dict(img="cm-include.jpg", inset=True, alt="Pre-referendum table with Include Y/N toggles for five projects, totalling $791,500, and a Send to Post-Ref button",
                        cap="Before the vote, one toggle per project decides what goes on the ballot, and the total updates as you go."),
                   dict(img="cm-post.jpg", inset=True, alt="Post-referendum view tracking budget against actual spend, with over and under amounts for each project",
                        cap="After the vote, every approved project is tracked against its budget, with overages flagged.")]),
        dict(lab="Decisions", h="Fit their workflow, not ours", body=[
            "<p>The firm already had habits that worked. Most of our decisions came from noticing one of them and building around it.</p>",
            decisions([
                ("AI drafts, people approve", "Gemini 2.5 Flash reads an audit PDF and drafts each recommended project as a row, but nothing reaches the table until someone on staff approves it.", "The whole point was fewer mistakes, so the tool couldn't become a new source of them."),
                ("We tested the prompts against their real sheets", "We compared prompting approaches, and role-based prompts produced rows closest to the firm's real spreadsheets. We also found that sending scanned PDFs straight to Gemini's vision model was faster than extracting the text first.", None),
                ("We dropped server-side rendering", "We planned for it, then realized only one person edits a table at a time. A simpler client-rendered app matched how the firm actually works, with less to run and pay for.", None),
                ("We kept their deliverable", "Clients already expected Google Sheets, so exports land there in the same format, with one tab per category and empty columns left out.", "Their clients never had to learn that anything changed."),
            ])],
             figs=[dict(video="cm-scan.mp4", poster="cm-scan.jpg", inset=True,
                        alt="Gemini reads a facilities report and lists five recommended projects with their costs",
                        cap="Gemini reads the audit PDF and drafts each recommended project, with its cost, for staff to approve.")]),
        dict(lab="Outcome", h="Live, and about to meet real projects", body=[
            "<p>The app runs on AWS. Next is a trial period with the firm's staff, so they can log real issues on real projects before we hand it over. That trial is the real test of our goal: whether the same mistake ever has to be fixed twice.</p>"]),
        dict(lab="Reflection", h="What I'd tell past me", body=[
            decisions([
                ("Know exactly what you're paying for", "Our first month on AWS cost $120 we didn't expect.", None),
                ("Switching tools partway through is fine", "Server-side rendering and text extraction both looked right at the start. When something fit the problem better, the earlier choice wasn't worth defending.", None),
                ("Security starts on day one", "For the people using the app, and for the team building it.", None),
            ])]),
    ],
    links=[("Read the project overview", "https://github.com/voh0919/Solutions-Architecture")],
))

P.append(dict(
    slug="signman", name="SignMan", color="#1F3BFF", cover="signman-cover.mp4",
    kind="Princeton AI4ALL, summer 2024",
    lead="A free browser game that makes learning to fingerspell in American Sign Language more accessible, and a lot more fun.",
    meta=[("Role", "Solo designer and developer"), ("Timeline", "Summer 2024"), ("Scope", "Sign-reading model and browser game"), ("Tools", "MediaPipe, PyTorch, ONNX")],
    hero=dict(video="signman-demo.mp4", poster="signman-demo.jpg",
              alt="A person fingerspells E, A, L and B to the webcam; the game tracks their hand, reads each letter and fills in the word BELLE"),
    glance=[("Problem", "Practising fingerspelling alone is hard to keep up, and getting feedback usually means having someone fluent nearby."),
            ("Solution", "Hangman you play by signing to your webcam. A model in your browser reads each letter, so you get instant feedback for free."),
            ("Outcome", "Live on the web, with nothing to install. It works with or without a camera, and no video ever leaves your computer.")],
    sections=[
        dict(lab="Overview", h="Learning to sign, as a game", body=[
            hmw("How might we make learning sign language more accessible, and more fun?"),
            "<p>I built SignMan at Princeton AI4ALL, a fully funded summer program in machine learning and AI ethics. It's hangman, except every guess is a letter you fingerspell to your webcam.</p>",
            "<p>I wanted anyone with a browser to be able to practise, with nothing to buy, download or sign up for, and to want to come back for another round.</p>"]),
        dict(lab="The problem", h="Fun only works if it's fair", body=[
            "<p>Practice sticks when it feels like play, which is why I chose a game everyone already knows. But hangman is unforgiving on purpose: six wrong guesses and you lose. A sign-reading model is always a little unsure, especially while your hand moves between letters.</p>",
            insight("If the model misreads a sign, a beginner loses a guess for something they did right. That feels like the game cheating, and it's exactly the moment someone new gives up. The design had to absorb the model's uncertainty instead of passing it on."),
            "<p>So every decision below aims at the same two things: easy to start, and fair once you're playing.</p>"]),
        dict(lab="How it works", h="21 points on a hand", body=[
            "<p>MediaPipe Hands tracks 21 keypoints on your hand in every frame. Their coordinates go into a small PyTorch network that I exported to ONNX, so it runs right in the browser, and the letter it reads becomes your guess.</p>"],
             figs=[dict(video="sm-read.mp4", poster="sm-read.jpg", inset=True,
                        alt="The camera feed tracks 21 points on a hand and the readout settles on the letter L, then B",
                        cap="The readout only settles on a letter once the hand holds steady, and shows how confident it is.")]),
        dict(lab="Decisions", h="Open to everyone, forgiving to beginners", body=[
            decisions([
                ("Nothing to install", "SignMan runs entirely in the browser, model included. Open a link and you're playing.", "Every extra step before the first round is a step where someone gives up."),
                ("Lock in only when steady", "A letter appears only after it holds for several frames, and you confirm it with Space or Lock in.", "A half-formed sign, or a hand moving between letters, never costs a beginner a guess."),
                ("No camera, no problem", "J and Z need motion, which the model can't read, so an on-screen keyboard covers them, and the whole game also works without a camera.", "Nobody gets locked out because of their setup, or because of what the model can't do yet."),
                ("Private by default", "No video is ever uploaded.", "Turning on a camera is a lot to ask. Keeping it on the device makes that ask smaller, which mattered in a program built around AI ethics."),
            ])],
             figs=[dict(img="sm-word.jpg", inset=True, alt="The word ELLE filled in letter by letter, with five misses left",
                        cap="Guessed letters drop into the word."),
                   dict(pair=[dict(img="sm-miss.jpg", inset=True, alt="Status panel: a hangman figure with five of six misses left"),
                              dict(img="signman-cover.jpg", alt="Hand skeleton signing B next to the letter it reads")],
                        cap="Each miss adds a piece to the figure, and the hand skeleton shows exactly what the model sees, so you can adjust your sign.")]),
        dict(lab="Outcome", h="Go on, try it", body=[
            "<p>SignMan is live. Open the link, allow your camera and start signing, or play with the keyboard if you'd rather not.</p>"]),
        dict(lab="Reflection", h="What I learned", body=[
            decisions([
                ("Accessible means easy to start", "The model was the hard part to build, but the decisions that mattered most were about removing reasons not to play.", None),
                ("Design for the model's mistakes", "Accuracy was never going to be perfect, so the experience around a wrong read mattered as much as the model itself.", None),
            ])]),
    ],
    links=[("Play SignMan", "https://voh0919.github.io/SignMan/"), ("GitHub", "https://github.com/voh0919/SignMan")],
))

P.append(dict(
    slug="gloop", name="Gloop", color="#1E6091", cover="gloop-cover.mp4",
    kind="Personal project, iPhone app, 2026",
    lead="Screen-time limits are easy to ignore when you set them yourself. In Gloop, your friends hold the key.",
    meta=[("Role", "Designer and developer"), ("Timeline", "2026"), ("Scope", "iPhone app for iOS 17"), ("Tools", "SwiftUI, Supabase")],
    hero=dict(video="gloop-demo.mp4", poster="gloop-demo.jpg",
              alt="Alex runs out of Instagram time and asks Sam for 15 more minutes. Sam slimes the first request out; Alex asks again with a photo of the finished essay, and Sam says yes."),
    glance=[("Problem", "A limit you set for yourself is one tap away from being ignored."),
            ("Solution", "An iPhone app where more time means asking a friend, and your remaining time is a creature you can watch shrink."),
            ("Outcome", "The full flow runs in the Simulator on mock data, with sign-in already live on Supabase.")],
    sections=[
        dict(lab="Overview", h="Limits are easy to ignore", body=[
            hmw("How might we make screen time limits harder to ignore, without making them feel like punishment?"),
            "<p>Phones already let you set app limits. The trouble is who holds the override: the same person the limit is meant to stop.</p>",
            insight("Willpower isn't the missing piece. Accountability is. A limit means more when getting around it means asking someone you trust.")]),
        dict(lab="The solution", h="Ask, and you might get slimed", body=[
            "<p>In Gloop, the friends and family you choose hold the key to your distracting apps. Tap a limited app and you land on a block screen. From there you can ask a keyholder for more time, with a photo or video if you want to make your case.</p>",
            "<p>A yes pops the lock open with confetti and a note. A no gets you slimed. Between requests, your crew can send nudges and hearts, and a board ranks everyone by streak or by how much they're cutting back.</p>"],
             figs=[dict(img="gloop-flow.jpg", alt="Three iPhone screens: Instagram locked, a request for 15 more minutes with a photo, and the yes with confetti",
                        cap="Locked, asked, answered.")]),
        dict(lab="Decisions", h="Make it feel alive", body=[
            "<p>The hard part wasn't the lock. It was making a limit something people want to keep, and making it easy for a friend to say no.</p>",
            decisions([
                ("Time you can see", "Your remaining time is a jelly creature that wobbles, blinks and shrinks as you use it, fading from slime green to deep ocean blue and getting sleepy as you run low.", "A creature running out of energy is much harder to shrug off than a progress bar."),
                ("A playful no", "Saying no to a request is a goo splat instead of a cold rejection.", "Turning down a friend is the hardest part of holding their key, so I made it the funniest part."),
                ("Consent first", "Inviting someone walks through who holds the key, buddy or family, and a consent screen. A setting decides how answers count once two or more people hold your key.", "Handing someone control over your phone should never happen by accident."),
            ])],
             figs=[dict(img="gloop-blob.jpg", alt="Two iPhone screens: the jelly creature full and green, then small, blue and sleepy",
                        cap="The same day at 15 minutes left and near zero."),
                   dict(video="gloop-slime.mp4", poster="gloop-slime.jpg", alt="A request is turned down and the screen gets slimed",
                        cap="Saying no, the Gloop way.")]),
        dict(lab="Outcome", h="Alive, in the Simulator", body=[
            "<p>Gloop runs on mock data so the whole flow can be tried in the Simulator, and sign-in with email, Google and Apple already runs on Supabase.</p>"]),
        dict(lab="Reflection", h="What I learned", body=[
            decisions([
                ("Design the hard moment first", "Saying no to a friend was the moment most likely to make people quit, so it got the most care.", None),
                ("Feelings beat numbers", "A shrinking creature says more than a countdown, because you can feel it.", None),
            ])]),
    ],
    links=[("See the code on GitHub", "https://github.com/voh0919/Gloop")],
))

P.append(dict(
    slug="block-market", name="Block Market", color="#C41230", cover="bm-cover.mp4",
    kind="Growth and product at a campus startup, 2026",
    lead="A marketplace for unused meal swipes only works when buyers and sellers show up together. My job is getting both sides there.",
    meta=[("Role", "Growth Strategist"), ("Timeline", "Nov 2026 to now"), ("Scope", "Growth, marketing and product design"), ("Tools", "Figma")],
    hero=dict(img="bm-home.jpg", url="blockmarket.app", alt="The Block Market homepage: Save money on campus dining, with a campus picker and the spots open now at Carnegie Mellon"),
    glance=[("Problem", "A two-sided marketplace has to grow buyers and sellers at the same pace, on four campuses at once."),
            ("My role", "Bring in buyers and sellers across CMU, Pitt, Duquesne and NYU, design new features in Figma, and make our short videos."),
            ("Outcome", "More than 180K views across 40 short videos on Instagram and TikTok so far.")],
    sections=[
        dict(lab="Overview", h="Waste not, pay less", body=[
            hmw("How might we make sure no meal swipe goes to waste?"),
            "<p>On the same campus, one student's swipes expire unused while another pays full price at the same dining spots. Block Market connects them. Students with extra swipes order food for classmates, who pay less than restaurant prices, and the sellers earn money for meals they would otherwise lose.</p>"],
             figs=[dict(img="bm-how.jpg", url="blockmarket.app", inset=True, alt="How it works: order from any spot, a student orders it for you, pick up and eat, beside an order card showing pickup code 4192",
                        cap="Buyers order from any campus spot, a student with swipes places it, and they pick up with a code.")]),
        dict(lab="The problem", h="Two sides, one start", body=[
            "<p>A marketplace fixes both problems at once, but only when enough buyers and sellers show up together. Grow one side without the other and orders sit unclaimed, or sellers have nothing to do.</p>",
            insight("Every piece of growth work has to reach both sides at once: students who want cheaper food, and students with swipes to sell.")]),
        dict(lab="My role", h="Growth and product, both sides", body=[
            "<p>I joined in November 2026. I work on bringing in buyers and sellers across CMU, Pitt, Duquesne and NYU, and on designing new product features in Figma.</p>",
            "<p>A big part of my work is the short videos I plan, film and edit: street interviews, campus food reviews and meme edits. I start from what students already complain about, like expiring swipes and pricey matcha, and turn it into something they'd watch to the end.</p>",
            '<div class="stats"><div><b>180K+</b><span>views across 40 short videos</span></div><div><b>139K+</b><span>Instagram views and 354 followers</span></div><div><b>43K+</b><span>TikTok views and 1.7K likes</span></div></div>',
            '<div class="reels">'
            '<a href="https://www.instagram.com/reel/Df3LdmvBeqW/" target="_blank" rel="noopener" style="--c:#ECE6DC;--f:#18181B"><small>Instagram</small><strong>Did you know CMU had sushi?</strong><em>17.9K views</em></a>'
            '<a href="https://www.instagram.com/reel/DfzLXvhv27i/" target="_blank" rel="noopener" style="--c:#184E77;--f:#fff"><small>Instagram</small><strong>Should colleges require freshmen to have a meal plan?</strong><em>14.7K views</em></a>'
            '<a href="https://www.instagram.com/reel/Df57BQ7gSJm/" target="_blank" rel="noopener" style="--c:#F7A35C;--f:#18181B"><small>Instagram</small><strong>The Exchange is goated</strong><em>10.6K views</em></a>'
            '</div>'],
             figs=[dict(img="bm-tracker.jpg", url="blockmarket.app", inset=True, alt="Meal plan tracker for the Red Plan at CMU: 10 days left, with meals eaten, sold and planned for each day",
                        cap="The meal plan tracker turns a balance into how many meals to eat or sell each day.")]),
        dict(lab="Outcome", h="Early, and growing", body=[
            "<p>Block Market is live on four campuses. My part is new, so the numbers above are a start, and I'll add results here as they come in.</p>"]),
        dict(lab="Reflection", h="What I'm learning", body=[
            decisions([
                ("Start where the audience already is", "The videos that travel furthest start from something students already talk about, not from the product.", None),
                ("Growth is a product problem too", "Bringing people in only works if what they find keeps both sides happy, so the videos and the features have to move together.", None),
            ])]),
    ],
    links=[("Visit blockmarket.app", "https://blockmarket.app"), ("Instagram", "https://instagram.com/blockmarketapp"), ("TikTok", "https://www.tiktok.com/@blockmarketapp")],
))

for i, p in enumerate(P):
    nxt = P[(i + 1) % len(P)]
    (HERE / f'{p["slug"]}.html').write_text(page(p, nxt))
    print("wrote", p["slug"])
