#!/usr/bin/env python3
"""Writes Ezra's public pages: /texacuna/ezra and the five pages under it.
The words live in this file; never edit those pages by hand. The tracking block and the
TexAcuna Labs lockup are cut from texacuna/apply-for-ezra.html, so they cannot drift.
Run: python3 scripts/make-ezra.py"""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
SRC = (R / 'texacuna/apply-for-ezra.html').read_text(encoding='utf8')
GATE = re.search(r'<script id="tag-074">.*?</script>', SRC, re.S).group(0)
LOCK = re.search(r'<a class="lg" href="/texacuna">(<svg.*?</svg>)', SRC, re.S).group(1)
B = '/texacuna/ezra'
NAV = [('see-it-work', 'See it work'), ('how-it-works', 'How it works'), ('who-its-for', 'Who it&rsquo;s for'), ('pricing', 'Pricing')]
SIGN = 'https://app.ezracrm.com/'
FONT = 'https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700&display=swap'

def big(k, h=780): return f'<div class="win lg"><div class="stage-s" data-w="1280" data-h="{h}" data-big="{k}"></div></div>'
def small(k): return f'<div class="phone sm"><div class="stage-s" data-w="360" data-h="740" data-small="{k}"></div></div>'

CLOSE = f'''<section class="sec navy close"><h2>See Ezra on your own kind of book.</h2><p class="lead">A person walks you through it. No payment, no pressure.</p><div class="acts"><a class="btn" href="{B}/book-a-demo">Book a demo</a></div></section>'''

HOME = f'''<section class="hero"><h1>Every client remembered.</h1><div><p class="lead">Ezra is the CRM and commissions system built inside a working insurance agency, for insurance agencies.</p><div class="acts"><a class="btn" href="{B}/book-a-demo">Book a demo</a><a class="txt" href="{B}/see-it-work">See it work</a></div></div></section>
<section class="state" id="state" aria-label="A carrier statement, checked line by line">
<p class="who">One carrier statement, 1,284 lines, each one checked against the book. Sample agency.</p>
<div class="sums"><div><span>The statement says</span><b>$14,382.50</b></div><div><span>Matched to a client and an agent</span><b id="m">$0.00</b></div><div class="d"><span>Difference</span><b id="d">$14,382.50</b></div></div>
<div class="field"><canvas aria-hidden="true"></canvas></div>
<div class="card" aria-live="polite"><div class="ask"><p>Line 1,205 is on nobody&rsquo;s list.</p><p class="big">Bastian Oakhollow, $27.00</p><p>Ezra won&rsquo;t guess, and it won&rsquo;t close the month.</p><p class="q">Whose client is this?</p><div class="pick"><button type="button">Dario Linden</button><button type="button">Lena Brooks</button><button type="button">Nora Vale</button></div></div>
<div class="after"><p class="big" tabindex="-1">Difference $0.00. Balanced.</p><p>Bastian is on <span id="whose">Dario Linden</span>&rsquo;s list now, and the $27.00 gets paid to the right person.</p><div class="acts"><a class="btn" href="{B}/book-a-demo">Book a demo</a><button class="txt" type="button" id="again">Check it again</button></div></div></div>
</section>
<section class="crack"><div class="pin"><div class="h"><div><h2>Agencies lose money in the cracks between their tools.</h2><p class="lead">Nobody is doing anything wrong. The tools were just never built for how an agency works.</p></div><div><h2>One client, one page.</h2><p class="lead">Whoever picks up the phone knows the whole story before they say hello.</p></div></div>
<figure class="scrap"><div class="sheet"><i></i><span class="hd">Name</span><span class="hd">Cell</span><span class="hd">Agent</span><i>211</i><span>Quillfeather, T</span><span>555-0163</span><span>Owen</span><i>212</i><span class="me">Quillpractice, E</span><span class="me">555-0177</span><span class="me">???</span><i>213</i><span>Quinn, R</span><span></span><span>Nora</span></div><figcaption>The spreadsheet</figcaption></figure>
<figure class="scrap"><div class="paper"><b>Carrier statement, page 31</b><p><span>LARKSPUR INES</span><span>46.00</span></p><p class="me"><span>QUILLPRACTICE ELENA</span><span>24.00</span></p><p><span>OAKHOLLOW BASTIAN</span><span>27.00</span></p></div><figcaption>The carrier&rsquo;s report</figcaption></figure>
<figure class="scrap"><div class="note">Elena Q. called. Something about a letter? Call her back!</div><figcaption>The sticky note</figcaption></figure>
<figure class="scrap"><div class="cal"><small>Monday, December 28</small><div><b>Elena, 10:00 AM</b><small>North office</small></div></div><figcaption>Somebody&rsquo;s phone</figcaption></figure>
<div class="one">{big('client')}{small('client')}</div></div></section>
<section class="sec navy owner"><div class="hd"><h2>The owner sees the whole floor.</h2><p class="lead">Who worked their desk today, who&rsquo;s behind and what&rsquo;s stuck usually lives in someone&rsquo;s head. In Ezra it&rsquo;s the first thing the owner sees.</p></div>
<div class="asks" role="tablist" aria-label="What an owner asks"><button type="button" role="tab" id="t1" aria-controls="p1" aria-selected="true">How is the business doing?</button><button type="button" role="tab" id="t2" aria-controls="p2" aria-selected="false" tabindex="-1">What is stuck right now?</button><button type="button" role="tab" id="t3" aria-controls="p3" aria-selected="false" tabindex="-1">Who needs a hand?</button><button type="button" role="tab" id="t4" aria-controls="p4" aria-selected="false" tabindex="-1">What do I do today?</button></div>
''' + ''.join(f'<div class="panel" role="tabpanel" id="p{i}" aria-labelledby="t{i}"{"" if i == 1 else " hidden"}>{big(k)}{small(k)}</div>' for i, k in enumerate(['biz', 'stuck', 'teams', 'desk'], 1)) + f'''</section>
<section class="proof"><div class="pic" role="img" aria-label="The Texaswide Insurance office in Edinburg, Texas, at night"></div><div class="in"><h2>Already working, every day, at real agencies.</h2><dl><dt>Built in our own agency</dt><dd>Every screen was shaped by the people who use it all day at Texaswide Insurance in Edinburg, Texas. They have worked in Ezra since August 2026.</dd><dt>Tested on our own money</dt><dd>Our own commission statements balance to the cent in Ezra, and every dollar traces back to the line it came from.</dd><dt>Tested. Tested. Trusted.</dt><dd>Ezra comes from <a class="txt" style="min-height:0" href="/texacuna">TexAcuna Labs</a>, where nothing goes to another business until it works in ours.</dd></dl></div></section>
{CLOSE}'''

SEE = f'''<section class="head"><h1>Watch Ezra do the work.</h1><p class="lead">These screens are filled with a made-up agency. No real client is on this page.</p></section>
<section class="sec navy" style="padding-top:clamp(56px,7vw,110px)"><div class="split"><h2>Commissions to the penny.</h2><p class="lead">Load the carrier statement. Ezra matches every line to your book, prices each agent&rsquo;s pay, nets the chargebacks and won&rsquo;t close the month until the difference reads zero.</p></div>{big('comm')}{small('comm')}
<div class="rows" style="margin-top:60px"><div class="row"><h3>Every line matched</h3><p>Each statement line ties to the client and the agent who wrote it.</p></div><div class="row"><h3>Nothing paid on a guess</h3><p>A line that matches nobody goes to a person to decide, before anyone is paid.</p></div></div></section>
<section class="sec"><div class="split"><h2>The whole story, newest first.</h2><p class="lead">Calls, notes, texts, emails and visits on one timeline. The next step sits at the top, with who has it and when it&rsquo;s due.</p></div>{big('client')}{small('client')}</section>
<section class="sec navy"><div class="split" style="margin-bottom:0"><h2>In English, y en espa&ntilde;ol.</h2><p class="lead">Each person picks their language, and Ezra follows them to the phone in their pocket. The same desk, the same clients, the same numbers.</p></div><div class="phones">''' + ''.join(f'<div class="phone"><div class="stage-s" data-w="360" data-h="740" id="{i}"></div></div>' for i in ['esOwner', 'esStuck', 'esClient']) + f'''</div></section>
{CLOSE.replace(' navy', '')}'''

HOW = f'''<section class="head"><h1>We bring your book over. Your team keeps working.</h1><p class="lead">Nobody signs in until the counts match.</p></section>
<section class="sec" style="padding-top:0"><div class="rows"><div class="row"><h2>We load your book.</h2><p>Send us your export. We bring in your clients, policies and agent lists and check the counts with you before anyone signs in.</p></div><div class="row"><h2>Your team works their desk.</h2><p>Each person signs in to their own desk: today&rsquo;s calls, follow-ups and appointments, in the order they matter.</p></div><div class="row"><h2>You see the whole agency.</h2><p>Scorecards show who&rsquo;s on pace, and every statement shows exactly what you were paid and what each agent is owed.</p></div></div></section>
<section class="sec" style="background:var(--cham)"><div class="split" style="margin:0"><h2>No export? No master list? Don&rsquo;t let that stop you.</h2><p class="lead" style="color:var(--ink)">If your clients live in paper files, a few spreadsheets or someone&rsquo;s memory, we&rsquo;ll help you pull them into one book first. You don&rsquo;t have to be good with computers to run on Ezra. It was built inside a working agency, for people who&rsquo;d rather be with clients than with software.</p></div></section>
{CLOSE}'''

WHO = f'''<section class="head"><h1>Made for agencies like the one it came from.</h1><p class="lead">Agencies that live on relationships and renewals, where every client has a name and a story, not just a policy number.</p></section>
<section class="sec" style="padding-top:0"><div class="rows"><div class="row"><h2>Independent</h2><p>You write with several carriers and need one book across all of them.</p></div><div class="row"><h2>Medicare and ACA</h2><p>Long statements, yearly renewals, and households that matter.</p></div><div class="row"><h2>2 to 25 people</h2><p>Big enough that the owner can&rsquo;t see every desk, small enough that every client still counts.</p></div></div><p class="lead" style="margin-top:34px">If you&rsquo;re a single agent who only needs a contact list, or a carrier-owned call center, Ezra is more than you need.</p></section>
<section class="proof navy"><div class="pic" role="img" aria-label="The Texaswide Insurance office in Edinburg, Texas, at night"></div><div class="in"><h2>Running Texaswide every day.</h2><p class="lead" style="margin-top:24px">Texaswide Insurance in Edinburg, Texas, has worked in Ezra all day, every day, since August 2026. Every screen was shaped by the people who sit at those desks.</p></div></section>
{CLOSE.replace(' navy', '')}'''

PRICE = f'''<section class="head"><h1>Three plans. Priced per login.</h1><p class="lead">Pick the one that fits how your agency works today. We share the price when we walk your team through Ezra.</p></section>
<section class="sec" style="padding-top:0"><div class="plans"><div><h2>Core</h2><p>The book, the desks and the reports.</p><ul><li>The client book and policies</li><li>Each person&rsquo;s own desk</li><li>The appointments board</li><li>One timeline per client</li><li>Reports, in English and Spanish</li></ul></div><div><h2>Plus</h2><p>Adds commissions and agent pay.</p><ul><li class="has">Everything in Core</li><li>Commissions, checked line by line</li><li>Agent pay statements</li></ul></div><div><h2>Complete</h2><p>Adds the owner&rsquo;s view.</p><ul><li class="has">Everything in Plus</li><li>The owner&rsquo;s home screen</li></ul></div></div>
<div class="acts"><a class="btn" href="{B}/book-a-demo">Book a demo</a></div></section>
<section class="sec" style="padding-top:0"><div class="rows"><div class="row"><h3>What counts as a login?</h3><p>One person who signs in. You only pay for the people who use it.</p></div><div class="row"><h3>When can I start?</h3><p>We are opening Ezra to other agencies a few at a time. Book a demo and we&rsquo;ll talk about when. No money is taken today.</p></div></div></section>'''

DEMO = f'''<section class="demo"><div><h1>See Ezra on your own kind of book.</h1><p class="lead">Tell us a little about your agency. A person reads it, gets back to you within one business day and walks you through Ezra. No payment, no pressure.</p><p class="lead">Already use Ezra? <a class="txt" style="min-height:0" href="{SIGN}">Sign in</a></p></div>
<form id="lead" action="https://formspree.io/f/meajpeko" method="POST"><input type="hidden" name="_subject" value="Ezra: Book a demo"><input type="hidden" name="page" value="{B}/book-a-demo"><input type="text" name="_gotcha" style="display:none" tabindex="-1" aria-hidden="true" autocomplete="off">
<div class="r2"><div><label for="f-name">Your name</label><input id="f-name" type="text" name="name" required autocomplete="name"></div><div><label for="f-company">Agency name</label><input id="f-company" type="text" name="company" required autocomplete="organization"></div></div>
<p id="reach" style="margin:6px 0 12px">Phone or email. One is enough.</p>
<div class="r2"><div><label for="f-phone">Phone</label><input id="f-phone" type="tel" name="phone" aria-describedby="reach" autocomplete="tel"></div><div><label for="f-email">Email</label><input id="f-email" type="email" name="email" aria-describedby="reach" autocomplete="email"></div></div>
<label for="f-size">People in the office</label><select id="f-size" name="size"><option value="" disabled selected>Choose one</option><option>Just me</option><option>2 to 5</option><option>6 to 10</option><option>11 to 25</option><option>More than 25</option></select>
<label for="f-lines">What you mostly write</label><select id="f-lines" name="main_lines"><option value="" disabled selected>Choose one</option><option>Mostly Medicare</option><option>Mostly ACA</option><option>Medicare and ACA</option><option>Life and other lines</option></select>
<button type="submit" class="btn">Book a demo</button><p class="err" role="status" aria-live="polite"></p><p class="small">Sending this shares the details typed above with the Edinburg office. What you type is never sold and never used for advertising. <a href="/privacy">Privacy</a></p>
<div class="ok"><h2 tabindex="-1">We got it.</h2><p class="lead" style="margin:18px 0 24px">A person will read it and get in touch with you within one business day.</p><a class="btn" href="{B}">Back to Ezra</a></div></form></section>'''

PAGES = {
 '': ('Ezra | CRM and commissions for insurance agencies', 'Every client remembered. Ezra is the CRM and commissions system built inside a working insurance agency, for insurance agencies.', HOME),
 'see-it-work': ('See Ezra work | Commissions, clients, Spanish', 'Watch Ezra check a carrier statement to the penny, open one client\u2019s whole story, and run in Spanish on a phone.', SEE),
 'how-it-works': ('How Ezra works | Moving your book over', 'We load your book and check the counts with you before anyone signs in. No export? We help you build one.', HOW),
 'who-its-for': ('Who Ezra is for | Independent agencies', 'Independent Medicare and ACA agencies with 2 to 25 people, like the one Ezra came from.', WHO),
 'pricing': ('Ezra pricing | Three plans, priced per login', 'Core, Plus and Complete. Priced per login, with the price shared on your demo.', PRICE),
 'book-a-demo': ('Book an Ezra demo', 'Tell us a little about your agency. A person reads it and walks you through Ezra. No payment, no pressure.', DEMO),
}

def page(slug, title, desc, body):
    url = 'https://acunargv.com' + B + ('/' + slug if slug else '')
    links = ''.join(f'<a href="{B}/{s}"{" aria-current=page" if s == slug else ""}>{n}</a>' for s, n in NAV)
    links = links.replace('aria-current=page', 'aria-current="page"')
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="x-build" content="__BUILD_SHA__">
<title>{title}</title>
<link rel="canonical" href="{url}">
<link rel="icon" href="/images/texacuna/icon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="/images/texacuna/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/images/texacuna/icon-180.png">
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://acunargv.com/images/ezra/share-1.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://acunargv.com/images/ezra/share-1.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONT}" rel="stylesheet">
<link rel="stylesheet" href="{B}/screens.css">
<link rel="stylesheet" href="{B}/ezra.css">
{GATE}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="brand" href="{B}" aria-label="Ezra by TexAcuna Labs, home"><i><img src="/images/texacuna/signal-mark.svg" alt="" width="34" height="34"></i><b>Ezra</b><span>by TexAcuna Labs</span></a><nav aria-label="Main">{links}<a href="{SIGN}">Sign in</a><a class="btn" href="{B}/book-a-demo">Book a demo</a></nav><details class="menu"><summary>Menu</summary><div>{links}<a href="{SIGN}">Sign in</a></div></details></header>
<main id="main" tabindex="-1">
{body}
</main>
<footer><div class="f1"><a href="/texacuna" aria-label="TexAcuna Labs">{LOCK}</a><ul>{''.join(f'<li><a href="{B}/{s}">{n}</a></li>' for s, n in NAV)}<li><a href="{SIGN}">Sign in</a></li><li><a href="/">The Acu&ntilde;a Organizations</a></li><li><a href="/privacy">Privacy</a></li><li><a href="/terms">Terms</a></li><li><a href="/privacy#choices">Your privacy choices</a></li></ul></div>
<p>Sign-in required for every screen. Health-grade hosting. BAA available on request.</p>
<p>AcunaRGV &middot; The Acu&ntilde;a Organizations &middot; 1117 E University Dr, Edinburg, TX 78539 &middot; <a href="tel:+19563810055">(956) 381-0055</a></p>
<p>TexAcuna Labs is Texacuna Labs LLC. Ezra is its product. Ezra is software for agencies and does not sell insurance.</p><p>&copy; 2026 The Acu&ntilde;a Organizations</p></footer>
<script defer src="/_vercel/insights/script.js"></script>
<script defer src="{B}/screens.js"></script>
<script defer src="{B}/ezra.js"></script>
</body>
</html>
'''

for slug, (t, d, b) in PAGES.items():
    f = R / 'texacuna' / ('ezra/' + slug + '.html' if slug else 'ezra.html')
    f.write_text(page(slug, t, d, b), encoding='utf8', newline='\n')
    print('wrote', f.relative_to(R))
