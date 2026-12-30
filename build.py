#!/usr/bin/env python3
"""Builds the static posteeze.com pages into ./public. Edit the content here, then run it."""
import json, pathlib, shutil, subprocess

APP_URL = "https://app.posteeze.com"
SITE_URL = "https://www.posteeze.com"  # the address the live site answers on
CONTACT = "support@posteeze.com"
COMPANY = "Skilleaze Global LLP"
ADDRESS = "1-260, Vidyapura House, Kabaka, Puttur, Dakshina Kannada 574220, Karnataka, India"
UPDATED = "17 December 2026"

OUT = pathlib.Path(__file__).parent / "public"


def head(title, desc, path="", ld=""):
    canon = f"{SITE_URL}/{path}/" if path else f"{SITE_URL}/"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<link rel="icon" href="/assets/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/assets/icon.svg">
<link rel="apple-touch-icon" href="/assets/icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#121417">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Posteeze">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE_URL}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Posteeze: your socials, on autopilot">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE_URL}/assets/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<header><div class="wrap nav">
<a href="/" aria-label="Posteeze home"><img src="/assets/logo-text-dark.svg" alt="Posteeze" width="170" height="30"></a>
<nav><a href="/#how">How it works</a><a href="/#features">Features</a><a href="/#pricing">Pricing</a><a href="{APP_URL}/auth/login">Sign in</a><a class="btn" href="{APP_URL}/auth">Get started</a></nav>
</div></header>
<main>
"""


FOOT = f"""</main>
<footer><div class="wrap row">
<div>&copy; 2026 Posteeze, a product of <a href="https://skilleaze.com">Skilleaze Global LLP</a>. All rights reserved.</div>
<nav><a href="/about/">About</a><a href="/guides/">Guides</a><a href="/locations/">Locations</a><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/data-deletion">Data deletion</a><a href="mailto:{CONTACT}">{CONTACT}</a></nav>
</div></footer>
</body>
</html>
"""

ICON = lambda d: f'<div class="ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#C6F432" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg></div>'
I_CAL = '<rect x="3" y="4" width="18" height="18" rx="3"/><path d="M16 2v4M8 2v4M3 10h18"/>'
I_SPARK = '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 17l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>'
I_AUTO = '<path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/>'
I_CHECK = '<path d="M20 6L9 17l-5-5"/>'
I_CHART = '<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>'
I_TEAM = '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21.5 19"/>'

ORBIT = """<svg class="orbit" viewBox="0 0 64 64" role="img" aria-label="Posteeze orbit mark">
<path d="M46 18 A20 20 0 1 0 52 32" fill="none" stroke="#C6F432" stroke-width="5" stroke-linecap="round"/>
<circle cx="50" cy="20" r="4" fill="#C6F432"/><circle cx="32" cy="32" r="4" fill="#C6F432"/></svg>"""

import json as _json, os as _os
CHANNEL_ICONS = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "channel_icons.json")))
CHANNELS = [c["name"] for c in CHANNEL_ICONS]

def channel_logo(c, size=22):
    glyph = (f'<path transform="translate(8 8) scale(0.8333)" d="{c["path"]}" fill="#fff"/>' if c["path"]
             else '<text x="18" y="24.5" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="17" fill="#fff">in</text>')
    return f'<svg width="{size}" height="{size}" viewBox="0 0 36 36" aria-hidden="true"><rect width="36" height="36" rx="9" fill="{c["bg"]}"/>{glyph}</svg>'

CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#C6F432" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>'

MOCKUP = """<div class="mock" role="img" aria-label="Posteeze calendar showing scheduled posts across Instagram, LinkedIn and TikTok">
<div class="mock-bar"><span></span><span></span><span></span><div class="mock-title">Week of 1 December</div></div>
<div class="mock-days">
<div class="day"><b>Mon</b><div class="post ig"><i>IG</i>New collection drop</div><div class="post li"><i>in</i>Hiring: designer</div></div>
<div class="day"><b>Tue</b><div class="post tt"><i>TT</i>Behind the scenes</div></div>
<div class="day"><b>Wed</b><div class="post li"><i>in</i>Client success story</div><div class="post ig"><i>IG</i>Reel: 3 quick tips</div></div>
<div class="day"><b>Thu</b><div class="post fb"><i>f</i>Weekend offer</div></div>
<div class="day"><b>Fri</b><div class="post ig"><i>IG</i>Team Friday</div><div class="post tt"><i>TT</i>Trend remix</div></div>
</div>
<div class="mock-ai"><span class="spark" aria-hidden="true">&#10022;</span><div><b>Trend spotted: new posts ready</b><small>2 designs and 1 video drafted from today's research</small></div><span class="mock-btn">Approve</span></div>
</div>"""

I_SEARCH = '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>'
I_IMAGE = '<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="9" cy="9" r="2"/><path d="M21 15l-5-5L5 21"/>'
I_VIDEO = '<rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-4v12l-6-4z"/>'
I_PEN = '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>'
I_CLOCK = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/>'

PLANS = [
  ("Starter", 20, "Schedule and post to all your channels. First month free.", False,
   ["First month free, no card needed", "Schedule and post to every channel", "Unlimited channels and businesses", "Post from Claude with the Posteeze connector", "Calendar, approvals by email and in the app", "No AI credits (choose Growth or Pro for AI)", "Cancel any time"]),
  ("Growth", 49, "Posting plus AI posts, designs and videos on autopilot.", True,
   ["Everything in Starter", "5,400 AI credits every month (about 200 AI posts)", "AI posts, designs and videos on autopilot", "Unused credits roll over", "Extra credit top-ups any time", "Cancel any time"]),
  ("Pro", 99, "For busy brands and agencies.", False,
   ["Everything in Growth", "10,900 AI credits every month (about 400 AI posts)", "Unused credits roll over", "Priority support", "Cancel any time"]),
]

def plan_card(name, price, tag, pop, feats):
    cls = "plan pop" if pop else "plan"
    badge = '<div class="badge">Most popular</div>' if pop else ""
    lis = "".join(f"<li>{CHECK}{f}</li>" for f in feats)
    btn = "btn" if pop else "btn ghost"
    return f'''<div class="{cls}">{badge}<h3>{name}</h3><p class="tag">{tag}</p>
<div class="price">{'<span class="amt">$0</span><span class="per"> first month, then $20/month</span>' if name == 'Starter' else f'<span class="amt">${price}</span><span class="per">/month</span>'}</div>
<a class="{btn} btn-block" href="{APP_URL}/auth?plan={name.lower()}">{'Start free' if name == 'Starter' else 'Choose ' + name}</a>
<ul>{lis}</ul></div>'''

HOME_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": f"{SITE_URL}/#organization", "name": "Posteeze", "url": f"{SITE_URL}/",
     "logo": f"{SITE_URL}/assets/icon-512.png", "email": CONTACT,
     "description": "Posteeze is an AI social media manager that researches, designs, writes and posts for a business, with the owner approving.",
     "parentOrganization": {"@type": "Organization", "name": "Skilleaze Global LLP", "url": "https://www.skilleaze.com/"}},
    {"@type": "WebSite", "@id": f"{SITE_URL}/#website", "url": f"{SITE_URL}/", "name": "Posteeze", "publisher": {"@id": f"{SITE_URL}/#organization"}},
    {"@type": "SoftwareApplication", "name": "Posteeze", "url": "https://app.posteeze.com", "applicationCategory": "BusinessApplication",
     "operatingSystem": "Web", "publisher": {"@id": f"{SITE_URL}/#organization"},
     "offers": [{"@type": "Offer", "name": n, "price": str(v), "priceCurrency": "USD"} for n, v in [("Starter", 20), ("Growth", 49), ("Pro", 99)]]},
]}) + "</script>\n"

INDEX = head("Posteeze: your AI social media manager",
             "Posteeze learns your business, researches your industry, designs posts and videos, and publishes to every channel on autopilot.", ld=HOME_LD) + f"""
<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy">
<div class="pill"><span class="dot" aria-hidden="true"></span>Now in early access</div>
<h1>Your AI social media manager, on <em>autopilot</em>.</h1>
<p class="lead">Posteeze learns your business, researches your industry every day, designs your posts and videos, and publishes them to every channel at the best time. You approve, it does the rest.</p>
<div class="cta"><a class="btn btn-lg" href="{APP_URL}/auth?plan=starter">Start free for a month</a><a class="btn btn-lg ghost" href="#demo">Watch the demo</a></div>
<ul class="trust">
<li>{CHECK}Nothing to connect: all AI included</li>
<li>{CHECK}Set up in 4 simple steps</li>
<li>{CHECK}First month of posting free, no card needed</li>
<li>{CHECK}Approve posts by email or in the app (WhatsApp coming soon)</li>
</ul>
</div>
{MOCKUP}
</div></section>

<section id="demo"><div class="wrap">
<div class="eyebrow">See it in action</div>
<h2>Watch Posteeze make and publish posts.</h2>
<p class="sub">A short demo: setup, AI-made posts and videos, approval, and publishing to every channel.</p>
<div class="demo-video"><iframe src="https://www.youtube-nocookie.com/embed/kZJGOt7yt3M?rel=0" title="Posteeze demo" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe></div>
</div></section>

<section class="strip" aria-label="Supported channels"><div class="wrap">
<p class="strip-title">Posts to every network your customers use</p>
<div class="channels">{''.join(f'<span class="ch">{channel_logo(c)}{c["name"]}</span>' for c in CHANNEL_ICONS)}<span>and more</span></div>
</div></section>

<section id="save"><div class="wrap save">
<div>
<div class="eyebrow">Replace a whole team</div>
<h2>A full social media team, for a fraction of the cost.</h2>
<p class="sub">In Dubai, a social media manager, a designer and a video editor together typically cost <strong>$4,000 to $8,000 a month</strong>. Posteeze does the research, design, video, writing and posting, from <strong>$49 a month</strong>. Just need scheduling? Starter is $20 a month, and your first month is free.</p>
<a class="btn btn-lg" href="#pricing">Compare plans</a>
</div>
<div class="vs">
<div class="vs-col"><div class="vs-h">In-house team</div><ul>
<li><span>Social media manager</span><b>$1,600+</b></li>
<li><span>Graphic designer</span><b>$1,100+</b></li>
<li><span>Video editor</span><b>$1,400+</b></li>
</ul><div class="vs-total"><span>Every month</span><b>$4,000+</b></div></div>
<div class="vs-col win"><div class="vs-h">Posteeze Growth</div><ul>
<li><span>Research and strategy</span><b>Included</b></li>
<li><span>Designs and AI videos</span><b>Included</b></li>
<li><span>Writing and posting</span><b>Included</b></li>
</ul><div class="vs-total"><span>Every month</span><b>$49</b></div></div>
<p class="fine">Team costs are typical UAE monthly salaries for each role (PayScale, Naukrigulf, GulfTalent, 2026), converted to USD.</p>
</div>
</div></section>

<section id="how"><div class="wrap">
<div class="eyebrow">How it works</div>
<h2>Set up in 4 steps. Then it runs itself.</h2>
<ol class="flow">
<li><span class="n">1</span><h3>Pick your channels</h3><p>Choose where you post: Instagram, TikTok, LinkedIn, Facebook, YouTube and more.</p></li>
<li><span class="n">2</span><h3>Connect them</h3><p>Sign in through each network's official login. We never see your passwords.</p></li>
<li><span class="n">3</span><h3>Tell the AI about your business</h3><p>Your products, audience, tone and goals. It becomes your brand brief.</p></li>
<li><span class="n">4</span><h3>Choose your plan and go</h3><p>Pick posts per month and where you approve them: the app or email. Then it plans, designs and schedules.</p></li>
</ol>
<div class="cta center"><a class="btn btn-lg" href="{APP_URL}/auth">Get started</a></div>
</div></section>

<section id="features"><div class="wrap">
<div class="eyebrow">Every day, on autopilot</div>
<h2>What your AI social media manager does for you.</h2>
<div class="grid">
<div class="card">{ICON(I_SEARCH)}<h3>Researches your industry</h3><p>Checks what is trending in your market every day and turns it into post ideas for your business.</p></div>
<div class="card">{ICON(I_CAL)}<h3>Plans your calendar</h3><p>Builds a month of posts around your goals, offers and key dates, across every channel.</p></div>
<div class="card">{ICON(I_IMAGE)}<h3>Designs your creatives</h3><p>Creates on-brand images, carousels and graphics in your colours and style.</p></div>
<div class="card">{ICON(I_VIDEO)}<h3>Makes your videos</h3><p>AI videos, cinematic clips and motion graphics for Reels, TikTok and Shorts.</p></div>
<div class="card">{ICON(I_PEN)}<h3>Writes every caption</h3><p>Platform-ready captions and hashtags in your brand's voice, for every post.</p></div>
<div class="card">{ICON(I_CLOCK)}<h3>Posts at the best time</h3><p>Publishes everywhere at once, at the times your audience is most active.</p></div>
<div class="card">{ICON(I_CHART)}<h3>Learns what works</h3><p>Tracks reach and engagement, spots what goes viral and does more of it.</p></div>
<div class="card">{ICON(I_CHECK)}<h3>Approve from anywhere</h3><p>Get each post in the app or by email and approve with one tap, or ask for a change and AI redoes it. Or let it run on full autopilot.</p></div>
<div class="card">{ICON(I_TEAM)}<h3>Runs many brands</h3><p>Each brand gets its own brief, channels, calendar and approvals.</p></div>
</div>
</div></section>

<section id="tools"><div class="wrap split">
<div>
<div class="eyebrow">Powered by the best AI</div>
<h2>Cinematic AI video and studio-quality design, built in.</h2>
</div>
<div>
<p class="sub">Posteeze uses leading AI models for writing, image and video, including Claude, Higgsfield and Magnific. Claude art-directs every creative, and top image and video models bring it to life. Everything is built in: there are no AI accounts to connect.</p>
<div class="chips"><span>Claude</span><span>Higgsfield</span><span>Magnific</span><span>OpenAI</span></div>
<p class="sub small">Prefer working in Claude? Add Posteeze to Claude and schedule posts from a chat. Free for your first month.</p>
<a class="btn ghost" href="/claude">Add Posteeze to Claude</a>
</div>
</div></section>

<section id="pricing"><div class="wrap">
<div class="eyebrow">Pricing</div>
<h2>Simple plans, in US dollars.</h2>
<p class="sub">Every new business gets its <strong>first month of posting free</strong>, no card needed. Starter is scheduling and posting only. Growth and Pro add AI credits: an AI post with its design is about 27 credits ($0.27), a short video about 120 ($1.20). 100 credits = $1.</p>
<div class="plans">{''.join(plan_card(*p) for p in PLANS)}</div>
</div></section>

<section id="faq"><div class="wrap faq-wrap">
<div><div class="eyebrow">FAQ</div><h2>Questions, answered.</h2></div>
<div class="faq">
<details open><summary>Does it really post by itself?</summary><p>Yes. Once your plan is set, Posteeze creates and schedules your posts and publishes them on time. You can review each post first, or turn on full autopilot.</p></details>
<details><summary>How do I approve posts?</summary><p>However you like: a notification in the Posteeze app, or an email with each post and its picture. Tap Approve, or tap Ask for a change, type what you want, and AI redoes it. Or turn on full autopilot. Approving on WhatsApp is coming soon.</p></details>
<details><summary>Can Posteeze make videos with my own face and voice?</summary><p>Yes, with the AI twin add-on (opening soon). Upload a 1–2 minute video of yourself and Posteeze learns your face, gestures and voice, then writes and makes 30-second talking videos for Reels, TikTok and Shorts. It's $10 one-time, including your first twin video; after that each 30-second twin video is 480 credits ($4.80). You approve every video before it goes out.</p></details>
<details><summary>How do credits work?</summary><p>100 credits = $1. A post written and art-directed by Claude with a top-model image is about 27 credits, a short motion video about 120 and a cinematic video with sound about 600. AI credits come with the Growth and Pro plans, unused credits roll over, and you can top up any time. Starter has no AI credits: it is for scheduling and posting your own content.</p></details>
<details><summary>Is there a free trial?</summary><p>Yes. Every new business gets its first month of scheduling and posting free, no card needed. After that, Starter is $20 a month. AI posts, designs and videos come with Growth and Pro.</p></details>
<details><summary>How does it know my business?</summary><p>During setup you describe your business, audience, offers and tone. Posteeze turns that into a brand brief and uses it for every idea, design and caption.</p></details>
<details><summary>What kind of videos can it make?</summary><p>Short motion videos and cinematic clips with sound, sized for Reels, TikTok and YouTube Shorts, on every option.</p></details>
<details><summary>Do I need to share my social media passwords?</summary><p>No. You connect each account through the network's own official login, and you can disconnect it any time.</p></details>
<details><summary>Do I need my own AI accounts?</summary><p>No. Posteeze includes all the AI it uses: writing, images, video, voice and research. There is nothing to connect except your social accounts.</p></details>
<details><summary>Can I use Posteeze from Claude?</summary><p>Yes. Add Posteeze to Claude once, then ask Claude to write, schedule or check your posts in a normal chat. Posting from Claude is included in every plan, and free in your first month. <a href=\"/claude\">Connect Posteeze to Claude</a>.</p></details>
<details><summary>Can I use Posteeze just to schedule my posts?</summary><p>Yes. That is the Starter plan: $20 a month, and your first month is free. Schedule and publish your own posts and videos to every channel, from the app or from Claude.</p></details>
<details><summary>What currency do you charge in?</summary><p>All plans are priced and billed in US dollars.</p></details>
</div>
</div></section>

<section class="final"><div class="wrap final-box">
<h2>Put your social media on autopilot today.</h2>
<p>Set up in 4 steps. Your first posts are ready the same day.</p>
<div class="cta"><a class="btn btn-lg" href="{APP_URL}/auth?plan=starter">Start free for a month</a><a class="btn btn-lg ghost" href="mailto:{CONTACT}">Talk to us</a></div>
</div></section>

<div class="sticky-cta" id="sticky-cta"><a class="btn" href="{APP_URL}/auth">Get started</a></div>
<script>
(function(){{var bar=document.getElementById('sticky-cta');if(!('IntersectionObserver' in window)){{bar.classList.add('show');return;}}
var seen=new Set();var io=new IntersectionObserver(function(es){{es.forEach(function(e){{e.isIntersecting?seen.add(e.target):seen.delete(e.target);}});bar.classList.toggle('show',seen.size===0);}});
document.querySelectorAll('.hero .cta, .final-box .cta, .plans').forEach(function(el){{io.observe(el);}});}})();
</script>
""" + FOOT


def doc(path, title, desc, body, ld=""):
    return head(f"{title} | Posteeze", desc, path, ld) + f"""<div class="wrap"><article class="doc">
<h1>{title}</h1><p class="date">Last updated {UPDATED}</p>
{body}
</article></div>
""" + FOOT


INSTALL = "https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Posteeze&connectorUrl=https%3A%2F%2Fapp.posteeze.com%2Fmcp"

CLAUDE_DOC = doc("claude", "Posteeze for Claude", "Schedule and publish social media posts from Claude with the Posteeze connector.", f"""
<p>The Posteeze connector lets you schedule and publish posts to Instagram, Facebook, LinkedIn, TikTok, YouTube and other channels straight from a chat with Claude. Claude writes the post with you; Posteeze publishes it at the time you choose.</p>
<p><a class="btn" href="{INSTALL}">Add Posteeze to Claude</a></p>

<h2>Pricing</h2>
<p>Your first month is free, no card needed. After that, posting from Claude is part of the Starter plan ($20/month). Growth ($49) and Pro ($99) add AI credits for posts, designs and videos made by Posteeze. See <a href="/#pricing">pricing</a>.</p>

<h2>Set up</h2>
<ol>
<li>Create a free Posteeze account at <a href="{APP_URL}/signup?plan=starter">app.posteeze.com</a> and connect your social accounts through each network's official login.</li>
<li>In Claude, open <strong>Settings → Connectors</strong>, choose <strong>Add custom connector</strong> and enter <code>https://app.posteeze.com/mcp</code> (or use the button above).</li>
<li>Click <strong>Connect</strong>, sign in to Posteeze and allow access. Claude never sees your Posteeze password or your social media passwords.</li>
<li>In a chat, open the tools menu and make sure Posteeze is switched on.</li>
</ol>

<h2>What you can ask</h2>
<ul>
<li>"Which channels do I have connected in Posteeze?"</li>
<li>"Write a post about our weekend offer and schedule it to Instagram and Facebook tomorrow at 9am Dubai time."</li>
<li>"Post this image to LinkedIn now: https://example.com/photo.jpg"</li>
<li>"What do I have scheduled next week?"</li>
<li>"Delete the post about the open house."</li>
</ul>

<h2>Tools</h2>
<p>Read tools only look at your account. Write tools change something and Claude asks you before using them.</p>
<ul>
<li><strong>List connected channels</strong> (read): your connected social accounts.</li>
<li><strong>List businesses</strong> (read): the businesses (groups) in your account.</li>
<li><strong>Get posting rules for a channel</strong> (read): limits and options for each network.</li>
<li><strong>List scheduled and published posts</strong> (read): your calendar for a date range.</li>
<li><strong>List media library</strong>, <strong>Check media upload status</strong> (read).</li>
<li><strong>Get a link to connect a channel</strong> (read): returns a link you open to connect a new account.</li>
<li><strong>Schedule or publish a post</strong> (write): schedules a post, or publishes it now, to the channels you choose.</li>
<li><strong>Add media from a link</strong>, <strong>Upload media</strong>, <strong>Start a media upload</strong> (write): adds an image or video to your media library for a post.</li>
<li><strong>Run a channel action</strong> (write): fetches channel options a network needs before posting, such as a Pinterest board or a LinkedIn page.</li>
<li><strong>Change settings of a scheduled post</strong> (write): updates network options of a post that is not published yet.</li>
<li><strong>Delete a scheduled post</strong> (write, destructive): removes a post that has not been published yet.</li>
</ul>

<h2>Your data</h2>
<p>The connector only reaches the Posteeze account you signed in with. Posts you schedule appear on your Posteeze dashboard. You can disconnect at any time in Claude (Settings → Connectors) or remove social accounts in Posteeze. Read our <a href="/privacy">privacy policy</a> and <a href="/terms">terms</a>, or ask us to <a href="/data-deletion">delete your data</a>.</p>

<h2>Help</h2>
<ul>
<li><strong>"Your free month of posting has ended"</strong>: choose a plan in <a href="{APP_URL}/billing">Credits &amp; plan</a>, then try again.</li>
<li><strong>A channel is missing</strong>: connect it in the Posteeze app, then ask Claude to list your channels again.</li>
<li><strong>Connector shows an error after sign-in</strong>: remove it in Claude's Connectors settings and add it again.</li>
</ul>
<p>Support: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
""")


PRIVACY = doc("privacy", "Privacy Policy", "How Posteeze collects, uses and protects your data.", f"""
<p>This policy explains how {COMPANY}, a limited liability partnership registered in India at {ADDRESS} ("Posteeze", "we", "us"), handles personal data when you use the Posteeze website and app (the "Service"). Contact us at <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>

<h2>What we collect</h2>
<ul>
<li><strong>Account data:</strong> your name, email address and password (stored hashed), and the workspace you belong to.</li>
<li><strong>Connected social accounts:</strong> when you connect a channel, the platform gives us an access token and basic profile details (account name, ID, profile picture). We never receive your social media password.</li>
<li><strong>Content you create:</strong> posts, captions, images, videos, comments, schedules and settings.</li>
<li><strong>Analytics from platforms:</strong> metrics the platforms return for your connected accounts and posts, such as followers, reach and engagement.</li>
<li><strong>Technical data:</strong> IP address, browser type and logs needed to run and secure the Service.</li>
</ul>

<h2>How we use it</h2>
<ul>
<li>To publish and schedule the content you ask us to, on the accounts you connect.</li>
<li>To show you analytics for your own accounts and posts.</li>
<li>To provide AI writing and image features when you use them.</li>
<li>To run, secure, support and improve the Service, and to contact you about your account.</li>
</ul>
<p>We use data from connected platforms only to provide these features to you. We do not sell personal data, and we do not use platform data for advertising or to build profiles of you.</p>

<h2>Google user data (YouTube)</h2>
<p>When you choose to connect a YouTube channel, Posteeze asks Google for these permissions, and only these:</p>
<ul>
<li><strong>Basic profile</strong> (<code>userinfo.profile</code>): your Google account name, ID and profile picture, so we can show which account is connected.</li>
<li><strong>View your YouTube account</strong> (<code>youtube.readonly</code>): your channel's ID, title, handle and thumbnail, so you can pick the channel Posteeze publishes to.</li>
<li><strong>Manage your YouTube videos</strong> (<code>youtube.upload</code>): to upload the videos you approve in Posteeze, with the title, description, privacy setting and thumbnail you approved, at the time you scheduled.</li>
</ul>
<p><strong>How we use it.</strong> We use Google user data only to connect your channel and publish the videos you approve. Nothing is uploaded to YouTube unless you approve it. We do not read, change or delete your existing videos, comments, playlists or subscriptions.</p>
<p><strong>Storage and protection.</strong> We store your Google access and refresh tokens and your channel ID, name and thumbnail, encrypted in transit and stored securely on our servers. Only the systems that publish your posts can use them.</p>
<p><strong>Sharing.</strong> We do not sell Google user data or share it with anyone, except our hosting provider that runs the Service for us, or where the law requires it. We do not use it for advertising, and we do not use it to develop, improve or train AI or machine-learning models.</p>
<p><strong>Retention and deletion.</strong> We keep this data only while your YouTube channel is connected. When you disconnect YouTube in Posteeze, your Google tokens and channel details are deleted immediately. When you delete your account or ask us to delete your data, we delete all Google user data and tokens within 7 days. You can also revoke Posteeze's access at any time from your <a href="https://myaccount.google.com/permissions">Google account permissions page</a>, or ask us to delete your data at <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<p><strong>Limited Use.</strong> Posteeze's use and transfer of information received from Google APIs to any other app will adhere to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>
<p><strong>YouTube.</strong> Posteeze uses YouTube API Services. By connecting YouTube you agree to the <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a>, and Google's handling of your data is covered by the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>.</p>

<h2>Platform-specific terms</h2>
<ul>
<li><strong>YouTube:</strong> see "Google user data (YouTube)" above.</li>
<li><strong>Meta (Facebook, Instagram, Threads), LinkedIn, X, TikTok, Pinterest and others:</strong> access is granted through each platform's official login and can be revoked in that platform's settings or by disconnecting the channel in Posteeze.</li>
</ul>

<h2>Who we share it with</h2>
<ul>
<li><strong>Social platforms</strong> you connect, to publish your content and fetch your analytics.</li>
<li><strong>Service providers</strong> that host and run the Service on our behalf, including cloud hosting and, when you use AI features, an AI model provider that processes the prompt you submit.</li>
<li><strong>Authorities</strong> where the law requires it.</li>
</ul>

<h2>How long we keep it</h2>
<p>We keep your data while your account is active. When you disconnect a channel we immediately delete its access tokens and profile details. When you delete your account, we delete connected-account tokens and any Google or YouTube data within 7 days, and the rest of your account data and content within 30 days, except where the law requires us to keep it longer.</p>

<h2>Your rights</h2>
<p>You can access, correct, export or delete your data, and object to or restrict its processing. Email <a href="mailto:{CONTACT}">{CONTACT}</a> or follow the steps on our <a href="/data-deletion">data deletion page</a>.</p>

<h2>Security</h2>
<p>Data is encrypted in transit, access tokens are stored securely, and access to production systems is limited to staff who need it.</p>

<h2>Children</h2>
<p>The Service is not intended for anyone under 18.</p>

<h2>Changes</h2>
<p>We will post changes to this policy here and update the date above. For significant changes we will notify you by email or in the app.</p>
""")

TERMS = doc("terms", "Terms of Service", "The terms that govern your use of Posteeze.", f"""
<p>These terms are an agreement between you and {COMPANY}, a limited liability partnership registered in India at {ADDRESS} ("Posteeze", "we"). By creating an account or using the Service you accept them.</p>

<h2>The Service</h2>
<p>Posteeze lets you plan, create, schedule and publish content to social media accounts you connect, and view analytics for them.</p>

<h2>Your account</h2>
<ul>
<li>You must be at least 18 and give accurate information.</li>
<li>You are responsible for activity under your account and for keeping your login details safe.</li>
<li>You may only connect social accounts you own or are authorised to manage.</li>
</ul>

<h2>Your content</h2>
<p>You keep ownership of everything you create or upload. You give us permission to store, process and publish it only as needed to provide the Service. You are responsible for your content and for following each platform's own rules.</p>

<h2>Acceptable use</h2>
<p>Do not use Posteeze to post unlawful, infringing, deceptive or abusive content, to send spam, to manipulate platform engagement, or to try to break or overload the Service.</p>

<h2>Third-party platforms</h2>
<p>Publishing depends on the platforms' own APIs. If a platform changes or limits its API, some features may change or stop working. Your use of each platform is also governed by its terms, including the <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a> where you connect YouTube.</p>

<h2>Fees</h2>
<p>Any fees for paid plans are shown before you subscribe. [Add billing and refund terms here if you charge for Posteeze.]</p>

<h2>Availability and changes</h2>
<p>We work to keep the Service available but do not guarantee it will be uninterrupted. We may change features, and we will give notice of material changes to these terms.</p>

<h2>Ending your use</h2>
<p>You can stop using the Service and delete your account at any time. We may suspend accounts that break these terms.</p>

<h2>Liability</h2>
<p>To the extent the law allows, the Service is provided "as is", and we are not liable for indirect or consequential losses, or for posts that fail or are delayed because of a third-party platform.</p>

<h2>Governing law</h2>
<p>These terms are governed by the laws of India, and the courts of Karnataka have jurisdiction.</p>

<h2>Contact</h2>
<p><a href="mailto:{CONTACT}">{CONTACT}</a></p>
""")

DELETION = doc("data-deletion", "Data Deletion", "How to delete your Posteeze data or disconnect a social account.", f"""
<p>You can remove a single connected account, or delete everything Posteeze holds about you.</p>

<h2>Disconnect one social account</h2>
<ol>
<li>Sign in to Posteeze.</li>
<li>Open the channel's menu (the three dots next to it) and choose <strong>Delete Channel</strong>. If the channel still has scheduled posts, delete those first.</li>
<li>We delete that channel's access token straight away. You can also revoke access from the platform's own settings, for example Facebook: Settings &gt; Apps and Websites.</li>
</ol>

<h2>Delete your account and all data</h2>
<p>Email <a href="mailto:{CONTACT}?subject=Delete%20my%20Posteeze%20data">{CONTACT}</a> from the address on your account with the subject "Delete my Posteeze data". We confirm by email, delete your connected-account tokens and any Google or YouTube data within 7 days, and delete your account, posts and media within 30 days.</p>

<h2>Requests from Facebook or Instagram</h2>
<p>If you remove Posteeze from your Facebook or Instagram settings, we delete the data we received through that connection. To check the status of a request, email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
""")

ABOUT_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "AboutPage", "@id": f"{SITE_URL}/about/#webpage", "url": f"{SITE_URL}/about/", "name": "About Posteeze",
     "isPartOf": {"@id": f"{SITE_URL}/#website"}, "about": {"@id": f"{SITE_URL}/#organization"}},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE_URL}/"},
        {"@type": "ListItem", "position": 2, "name": "About", "item": f"{SITE_URL}/about/"}]}]}) + '</script>'

ABOUT = doc("about", "About Posteeze", "Posteeze is an AI social media manager by Skilleaze Global LLP. What it does, who it is for, plans and how to reach us.", f"""
<p><strong>Posteeze is an AI social media manager: it researches your industry, designs and writes posts and videos, and publishes them to your channels, and you approve each post first.</strong></p>
<h2>What it does</h2>
<p>Posteeze learns your business from your website and brand, plans posts for the month, designs images and videos, writes captions for each network and publishes at the right time. You approve posts by email or in the app. WhatsApp approvals are coming soon.</p>
<h2>Who it is for</h2>
<p>Business owners, shops, agencies and service businesses that want regular, on-brand social media without doing it all by hand. It works online, for businesses anywhere.</p>
<h2>Channels</h2>
<p>Instagram, Facebook, LinkedIn, TikTok, YouTube, Threads and more, connected through each network's official login.</p>
<h2>Plans</h2>
<p>Prices are in US dollars: Starter $20 a month, Growth $49 a month and Pro $99 a month. The first month of posting is free, and no card is needed. See <a href="/#pricing">pricing</a>.</p>
<h2>Who runs it</h2>
<p>Posteeze is a product of <a href="https://www.skilleaze.com/">Skilleaze Global LLP</a>, a limited liability partnership registered in India, and part of <a href="https://www.theeazegroup.com/">The Eaze Group</a>.</p>
<h2>How to start and contact us</h2>
<p>Start at <a href="{APP_URL}">app.posteeze.com</a>. Email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>Quick facts</h2>
<ul><li>Name: Posteeze</li><li>Type: AI social media manager (web app)</li><li>Website: www.posteeze.com</li><li>App: app.posteeze.com</li><li>Company: Skilleaze Global LLP</li><li>Group: The Eaze Group</li><li>Email: {CONTACT}</li><li>Plans: Starter $20, Growth $49, Pro $99 a month; first month of posting free</li></ul>
""", ABOUT_LD)

LLMS = f"""# Posteeze

> Posteeze is an AI social media manager. It researches your industry, designs and writes posts and videos, and publishes them to Instagram, Facebook, LinkedIn, TikTok, YouTube and Threads. The owner approves each post by email or in the app. Plans: Starter $20, Growth $49, Pro $99 a month (USD); the first month of posting is free. Company: Skilleaze Global LLP, part of The Eaze Group. Contact: {CONTACT}.

## Main pages
- [Home]({SITE_URL}/): what Posteeze does, features and pricing
- [About]({SITE_URL}/about/): facts about Posteeze, plans and contact
- [AI social media manager]({SITE_URL}/services/ai-social-media-manager/)
- [Social media scheduler]({SITE_URL}/services/social-media-scheduler/)
- [AI caption generator]({SITE_URL}/services/ai-caption-generator/)
- [Instagram post scheduler]({SITE_URL}/services/instagram-post-scheduler/)
- [Locations]({SITE_URL}/locations/): cities we serve
- [Guides]({SITE_URL}/guides/): articles
- [Posteeze for Claude]({SITE_URL}/claude/): post from Claude with the Posteeze connector
- [App](https://app.posteeze.com): sign up and sign in
"""

ROBOTS = "".join(f"User-agent: {b}\nAllow: /\n\n" for b in ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "Claude-SearchBot", "Claude-User", "ClaudeBot", "PerplexityBot"]) + "User-agent: *\nAllow: /\n"

INDEXNOW_KEY = "8934a67ea7f313a254936ac1d4155917"

MANIFEST = """{
  "name": "Posteeze",
  "short_name": "Posteeze",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#121417",
  "theme_color": "#121417",
  "icons": [
    {"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
    {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png"},
    {"src": "/assets/icon.svg", "sizes": "any", "type": "image/svg+xml"}
  ]
}
"""

if __name__ == "__main__":
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    root = pathlib.Path(__file__).parent
    for f in (root / "assets").iterdir():
        shutil.copy(f, OUT / "assets" / f.name)
    shutil.copy(root / "style.css", OUT / "style.css")
    shutil.copy(root / "assets" / "favicon.ico", OUT / "favicon.ico")
    (OUT / "index.html").write_text(INDEX)
    for name, html in [("privacy", PRIVACY), ("terms", TERMS), ("data-deletion", DELETION), ("claude", CLAUDE_DOC), ("about", ABOUT)]:
        (OUT / name).mkdir()
        (OUT / name / "index.html").write_text(html)
    (OUT / "site.webmanifest").write_text(MANIFEST)
    # Google Search Console ownership file; keep it, or verification is lost.
    (OUT / "googlefa2d30d6b13406ab.html").write_text("google-site-verification: googlefa2d30d6b13406ab.html")
    # Search Console file for the muneezahmed.com@gmail.com account (www property); keep it too.
    (OUT / "googlef8a61d87548dca46.html").write_text("google-site-verification: googlef8a61d87548dca46.html")
    (OUT / "robots.txt").write_text(ROBOTS + f"Sitemap: {SITE_URL}/sitemap.xml\n")
    (OUT / "llms.txt").write_text(LLMS)
    # IndexNow key file (Bing): keep it, it proves we own the site.
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{SITE_URL}/{p + '/' if p else ''}</loc></url>" for p in ["", "about", "privacy", "terms", "data-deletion", "claude"]) + "</urlset>\n")
    print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*.html")))
    # City and service pages (see seo/)
    subprocess.run(["node", str(root / "seo" / "build.mjs")], check=True)
