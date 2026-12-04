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
        f'<div><h3>{h}</h3><p>{p}</p>' + (f'<p class="why">{w}</p>' if w else "") + "</div>" for h, p, w in items) + "</div>"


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
<nav><div class="wrap"><a class="back" href="../index.html#work"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>Vivian Oh</a>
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
<aside class="next"><a href="{nxt["slug"]}.html" style="--nc:{nxt["color"]}"><div class="t"><small>Next project</small><b>{nxt["name"]}</b><span>{nxt["lead"]}</span></div>
<div class="v"><video src="{M}{nxt["cover"]}" poster="{M}{nxt["cover"].replace(".mp4", ".jpg")}" muted loop playsinline autoplay preload="none" aria-hidden="true"></video></div></a></aside>
</main>
<footer><div class="wrap"><a href="../index.html">Back to all work</a><span>© 2026 Vivian Oh</span></div></footer>
<div class="bdot" id="bdot" aria-hidden="true"><svg viewBox="-30 -30 60 60"><path id="bdP"/></svg></div>
<script src="case.js"></script>
</body>
</html>
"""


P = []

P.append(dict(
    slug="contract-manager", name="Contract Manager", color="#ECE6DC", cover="cm-cover.mp4",
    kind="Client work for Solutions Architecture, 2025–26",
    lead="One table that carries a school project from facilities audit to voter approval, so the numbers only get typed once.",
    meta=[("Collaborators", "Liam Strauser<br>Martina Lipczyk"), ("Timeline", "Sep 2025 to June 2026"),
          ("Scope", "Client web app, AI PDF extraction, AWS deployment"), ("Tools", "React, Express, PostgreSQL, AWS, Gemini")],
    hero=dict(video="contract-manager.mp4", poster="contract-manager.jpg",
              alt="A facilities report PDF is dropped in, AI extracts five projects into the pre-referendum table, and approved projects are sent to post-referendum tracking"),
    glance=[("The problem", "Every project's data was retyped across three spreadsheets, and nothing caught a wrong value or a broken formula."),
            ("What we built", "A web app with one standard table for all three stages, plus AI that drafts rows straight from audit PDFs."),
            ("Where it is", "Running on AWS and heading into a trial with the firm's staff before handover.")],
    sections=[
        dict(lab="The client", h="Our first real client", body=[
            "<p>For our senior capstone, Liam, Martina and I built software for Solutions Architecture, a small firm that designs public schools, municipal buildings and community centers. Its Principal runs large projects and still works hands-on in the drawings and the spreadsheets.</p>",
            "<p>Too much of his week went to correcting mistakes. We set one goal: he should never have to fix the same kind of error again.</p>"]),
        dict(lab="The problem", h="The same data, typed three times", body=[
            "<p>Each project moves through three stages, and each stage lived in its own file:</p>",
            '<ul class="pts"><li><b>Facilities audit</b>A stack of PDFs describing what every building needs.</li><li><b>Pre-referendum</b>A spreadsheet listing every possible project and its cost.</li><li><b>Post-referendum</b>A second spreadsheet for the projects voters approve, tracked against budget.</li></ul>',
            "<p>Audit details were copied in by hand. Overlapping information was retyped from one sheet to the next. Nothing stopped a wrong value or a broken formula, and every district's sheet looked a little different.</p>",
            '<p class="q">The mistakes weren\'t carelessness. The process gave them three chances to happen and no place to get caught.</p>']),
        dict(lab="What we built", h="One table, three stages", body=[
            "<p>Instead of three files that had to agree with each other, we built one place where a project lives from start to finish.</p>",
            '<ul class="pts"><li><b>A standard table</b>Designed from years of the firm\'s own spreadsheets. Cells only accept the right type of data, and formulas stay the same in every district.</li><li><b>Send to post-ref</b>One button carries every approved project into the next stage, so nothing gets retyped.</li><li><b>AI that drafts, people who decide</b>Gemini 2.5 Flash reads an audit PDF and drafts each recommended project as a row. Staff review every row before it\'s added.</li><li><b>Exports they already know</b>Google Sheets exports in the format clients already receive, with one tab per category and empty columns left out.</li></ul>'],
             figs=[dict(video="cm-scan.mp4", poster="cm-scan.jpg", inset=True,
                        alt="Gemini reads a facilities report and lists five recommended projects with their costs",
                        cap="Drop in an audit PDF and Gemini drafts each recommended project, with its cost, as a row.")]),
        dict(lab="Decisions", h="Fit their workflow, not ours", body=[
            "<p>The firm already had habits that worked. Most of our decisions came from noticing one of them and building around it instead of over it.</p>",
            decisions([
                ("Simpler rendering", "We planned server-side rendering, then realized only one person edits a table at a time. A simpler client-rendered app matched how the firm actually works.", "Less infrastructure to run and pay for, with nothing lost for the people using it."),
                ("Prompts, tested", "We compared prompting approaches, and role-based prompts produced rows closest to the firm's real spreadsheets. Scanned PDFs go straight to Gemini's vision model, which turned out faster than extracting the text first.", "We picked by comparing output against their real sheets, not by what sounded best."),
                ("A person approves every row", "The AI only ever drafts. Nothing reaches the table until someone on staff has looked at it.", "The whole point was fewer mistakes, so the tool couldn't become a new source of them."),
                ("Keep the deliverable", "Clients already expected Google Sheets, so exports land there in the same format.", "The firm's clients never had to learn that anything changed."),
            ])],
             figs=[dict(img="cm-include.jpg", inset=True, alt="Pre-referendum table with Include Y/N toggles for five projects, totalling $791,500, and a Send to Post-Ref button",
                        cap="Before the vote: one toggle per project decides what goes on the ballot, and the total updates as you go."),
                   dict(img="cm-post.jpg", inset=True, alt="Post-referendum view tracking budget against actual spend, with over and under amounts for each project",
                        cap="After the vote: every approved project is tracked against its budget, with overages flagged.")]),
        dict(lab="Where it stands", h="Live, and about to be tested for real", body=[
            "<p>The app runs on AWS. Next is a trial period with the firm's staff, so they can log real issues on real projects before we hand it over.</p>"]),
        dict(lab="What I learned", h="Things I'd tell past me", body=[
            '<ul class="pts"><li><b>Know exactly what you\'re paying for.</b>Our first month on AWS cost $120 we didn\'t expect.</li><li><b>Switching tools partway through is fine.</b>When something fits the problem better, the earlier choice isn\'t worth defending.</li><li><b>Security starts on day one.</b>For the people using the app, and for the team building it.</li></ul>']),
    ],
    links=[("Read the project overview", "https://github.com/voh0919/Solutions-Architecture")],
))

P.append(dict(
    slug="signman", name="SignMan", color="#1F3BFF", cover="signman-cover.mp4",
    kind="Princeton AI4ALL, summer 2024",
    lead="Hangman you play in American Sign Language. Fingerspell to your webcam, and a model in your browser turns each sign into a guess.",
    meta=[("Role", "Designer and developer"), ("Timeline", "Summer 2024"), ("Scope", "Sign-reading model and browser game"), ("Tools", "MediaPipe, PyTorch, ONNX")],
    hero=dict(video="signman-demo.mp4", poster="signman-demo.jpg",
              alt="A person fingerspells E, A, L and B to the webcam; the game tracks their hand, reads each letter and fills in the word BELLE"),
    glance=[("The question", "What if practising fingerspelling felt like a game?"),
            ("What I built", "A browser game with a small model that reads 21 points on your hand and turns each held sign into a letter."),
            ("Where it is", "Live on the web. Open it, allow your camera and start signing.")],
    sections=[
        dict(lab="Context", h="Spelled, not typed", body=[
            '<p class="q">What if practising fingerspelling felt like a game?</p>',
            "<p>I built SignMan at Princeton AI4ALL, a fully funded summer program in machine learning and AI ethics. The idea is simple: it's hangman, but every guess is a letter you sign with your hand.</p>",
            "<p>That simplicity set the bar. If the game misread a sign, a player would lose a guess for something they did right, so the decisions below are all about keeping the model fair to the person in front of the camera.</p>"]),
        dict(lab="How it works", h="21 points on a hand", body=[
            '<ul class="pts"><li><b>Find the hand</b>MediaPipe Hands tracks 21 keypoints on your hand in every frame.</li><li><b>Read the letter</b>Their coordinates go into a small PyTorch network, exported to ONNX so it runs right in the browser.</li><li><b>Play</b>The letter becomes your guess. Six wrong guesses and the game is over.</li></ul>'],
             figs=[dict(video="sm-read.mp4", poster="sm-read.jpg", inset=True,
                        alt="The camera feed tracks 21 points on a hand and the readout settles on the letter L, then B",
                        cap="The readout only settles on a letter once the hand holds steady.")]),
        dict(lab="Decisions", h="Make the model forgiving", body=[
            "<p>A sign-reading model will always be unsure sometimes. I designed the game so that uncertainty never lands on the player.</p>",
            decisions([
                ("Lock in only when steady", "A letter appears only after it holds for several frames, and you confirm it with Space or Lock in.", "A half-formed sign, or a hand moving between letters, never costs you a guess."),
                ("Private by default", "Everything runs in your browser. No video is ever uploaded.", "Turning on a camera is a lot to ask. Keeping it on the device makes that ask smaller."),
                ("Be honest about limits", "J and Z need motion, which the model can't read, so the on-screen keyboard covers them. The whole game also works without a camera.", "Saying what the model can't do is better than letting players find out by losing."),
            ])],
             figs=[dict(img="sm-word.jpg", inset=True, alt="The word ELLE filled in letter by letter, with five misses left",
                        cap="Guessed letters drop into the word."),
                   dict(pair=[dict(img="sm-miss.jpg", inset=True, alt="Status panel: a hangman figure with five of six misses left"),
                              dict(img="signman-cover.jpg", alt="Hand skeleton signing B next to the letter it reads")],
                        cap="Each miss adds a piece to the figure, and the hand skeleton shows exactly what the model sees.")]),
        dict(lab="Where it stands", h="Go on, try it", body=[
            "<p>SignMan is live. Open the link, allow your camera and start signing, or play with the keyboard if you'd rather not.</p>"]),
    ],
    links=[("Play SignMan", "https://voh0919.github.io/SignMan/"), ("GitHub", "https://github.com/voh0919/SignMan")],
))

P.append(dict(
    slug="gloop", name="Gloop", color="#1E6091", cover="gloop-cover.mp4",
    kind="iPhone app, 2026",
    lead="A screen-time app where the friends you trust hold the key to your distracting apps.",
    meta=[("Role", "Designer and developer"), ("Timeline", "2026"), ("Scope", "iPhone app for iOS 17"), ("Tools", "SwiftUI, Supabase")],
    hero=dict(video="gloop-demo.mp4", poster="gloop-demo.jpg",
              alt="Alex runs out of Instagram time and asks Sam for 15 more minutes. Sam slimes the first request out; Alex asks again with a photo of the finished essay, and Sam says yes."),
    glance=[("The question", "How might we make screen time limits harder to ignore, without making them feel like punishment?"),
            ("What I built", "An iPhone app where asking for more time goes to a friend, and your remaining time is a creature you can see."),
            ("Where it is", "The full flow runs in the Simulator on mock data, with sign-in already live on Supabase.")],
    sections=[
        dict(lab="The problem", h="Limits are easy to ignore", body=[
            '<p class="q">How might we make screen time limits harder to ignore, without making them feel like punishment?</p>',
            "<p>A limit you set for yourself is one tap away from being ignored. The person who set it is the same person trying to get around it.</p>",
            "<p>So Gloop moves the key. The friends and family you trust hold it instead, and getting more time means asking one of them.</p>"]),
        dict(lab="How it works", h="Ask, and you might get slimed", body=[
            '<ul class="pts"><li><b>Hit a limit</b>Tap a limited app and you land on a block screen.</li><li><b>Ask</b>Request more time from a keyholder, with a photo or video if you want to make your case.</li><li><b>Get an answer</b>A yes pops the lock open with confetti and a note. A no gets you slimed.</li><li><b>Keep each other going</b>Your crew can send nudges and hearts, and a board ranks everyone by streak or by how much they\'re cutting back.</li></ul>'],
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
        dict(lab="Where it stands", h="Alive, in the Simulator", body=[
            "<p>Gloop runs on mock data so the whole flow can be tried in the Simulator, and sign-in with email, Google and Apple already runs on Supabase.</p>"]),
    ],
    links=[("See the code on GitHub", "https://github.com/voh0919/Gloop")],
))

P.append(dict(
    slug="block-market", name="Block Market", color="#C41230", cover="bm-cover.mp4",
    kind="Campus marketplace, 2026",
    lead="Students with extra meal swipes order food for classmates, who pay less than restaurant prices. I help both sides find it.",
    meta=[("Role", "Growth Strategist"), ("Timeline", "Nov 2026 to now"), ("Scope", "Growth, marketing and product design"), ("Tools", "Figma")],
    hero=dict(img="bm-home.jpg", url="blockmarket.app", alt="The Block Market homepage: Save money on campus dining, with a campus picker and the spots open now at Carnegie Mellon"),
    glance=[("The problem", "A marketplace only works when buyers and sellers show up together, on four campuses at once."),
            ("What I do", "Bring in buyers and sellers across CMU, Pitt, Duquesne and NYU, design new features in Figma, and make our short videos."),
            ("So far", "More than 180K views across 40 short videos on Instagram and TikTok.")],
    sections=[
        dict(lab="The product", h="Waste not, pay less", body=[
            '<p class="q">How might we make sure no meal swipe goes to waste?</p>',
            "<p>On the same campus, one student's swipes expire unused while another pays full price at the same dining spots. Block Market connects them. Students with extra swipes order food for classmates, who pay less than restaurant prices, and the sellers earn money for meals they would otherwise lose.</p>",
            '<ul class="pts"><li><b>Buyers</b>Choose items from campus spots, pay with Apple Pay or a card, and pick up with a receipt screenshot.</li><li><b>Sellers</b>Claim open orders, place them on their meal plan, upload the receipt and withdraw earnings to Venmo.</li><li><b>Everyone</b>A meal plan tracker shows how many meals you need to eat or sell each day.</li></ul>'],
             figs=[dict(img="bm-how.jpg", url="blockmarket.app", inset=True, alt="How it works: order from any spot, a student orders it for you, pick up and eat, beside an order card showing pickup code 4192",
                        cap="Buying, in three steps."),
                   dict(img="bm-tracker.jpg", url="blockmarket.app", inset=True, alt="Meal plan tracker for the Red Plan at CMU: 10 days left, with meals eaten, sold and planned for each day",
                        cap="The tracker turns a meal plan balance into a daily number.")]),
        dict(lab="The problem", h="Two sides, one start", body=[
            "<p>A marketplace fixes both problems at once, but only when enough buyers and sellers show up together. Grow one side without the other and orders sit unclaimed, or sellers have nothing to do.</p>",
            "<p>That's why my work covers both sides: reaching students who want cheaper food, and students with swipes to sell.</p>"]),
        dict(lab="My role", h="Growth and product, both sides", body=[
            "<p>I joined in November 2026. I work on bringing in buyers and sellers across CMU, Pitt, Duquesne and NYU, and on designing new product features in Figma.</p>",
            "<p>A big part of my work is the short videos I plan, film and edit: street interviews, campus food reviews and meme edits. I start from what students already complain about, like expiring swipes and pricey matcha, and turn it into something they'd watch to the end.</p>",
            '<div class="stats"><div><b>180K+</b><span>views across 40 short videos</span></div><div><b>139K+</b><span>Instagram views and 354 followers</span></div><div><b>43K+</b><span>TikTok views and 1.7K likes</span></div></div>',
            '<div class="reels">'
            '<a href="https://www.instagram.com/reel/Df3LdmvBeqW/" target="_blank" rel="noopener" style="--c:#ECE6DC;--f:#18181B"><small>Instagram</small><strong>Did you know CMU had sushi?</strong><em>17.9K views</em></a>'
            '<a href="https://www.instagram.com/reel/DfzLXvhv27i/" target="_blank" rel="noopener" style="--c:#184E77;--f:#fff"><small>Instagram</small><strong>Should colleges require freshmen to have a meal plan?</strong><em>14.7K views</em></a>'
            '<a href="https://www.instagram.com/reel/Df57BQ7gSJm/" target="_blank" rel="noopener" style="--c:#F7A35C;--f:#18181B"><small>Instagram</small><strong>The Exchange is goated</strong><em>10.6K views</em></a>'
            '</div>']),
        dict(lab="Where it stands", h="Stay tuned", body=[
            "<p>Block Market is live. My part is new, and I'll add results here as they come in.</p>"]),
    ],
    links=[("Visit blockmarket.app", "https://blockmarket.app"), ("Instagram", "https://instagram.com/blockmarketapp"), ("TikTok", "https://www.tiktok.com/@blockmarketapp")],
))

for i, p in enumerate(P):
    nxt = P[(i + 1) % len(P)]
    (HERE / f'{p["slug"]}.html').write_text(page(p, nxt))
    print("wrote", p["slug"])
