#!/usr/bin/env python3
"""Writes the pages under Exclusiva, Alexandra's at Gwin and Alexandra's Plaza.

Run from the repo root:  python3 scripts/make-subpages.py
Then:                    node scripts/subpages-test.js

The words live in PAGES below, English and Spanish side by side. The logo, the
#074 tracking block and the footer are cut from the parent page, so they cannot
drift. Never edit a page this writes by hand.

Prices, sizes and features of the three homes are the ones on the live MLS
listings (read Dec 22 2026: 491595, 491592, 504879). If one changes, change it
here and on exclusiva.html in the same ticket.
"""
import html, json, os, re

SITE = 'https://acunargv.com'
TEL = 'tel:+19563810055'
AIR = 'https://www.airbnb.com/rooms/1623594129975804074'


def read(p):
    return open(p, encoding='utf-8').read()


def one(pattern, text, what):
    m = re.findall(pattern, text, re.S)
    if len(m) < 1:
        raise SystemExit('make-subpages: STOP, cannot find ' + what)
    return m[0]


EXC, GWIN, PLAZA = read('exclusiva.html'), read('alexandras-at-gwin.html'), read('alexandras-plaza.html')


def parts(src, name):
    nav = one(r'<nav[^>]*>.*?</nav>', src, name + ' nav')
    svgs = re.findall(r'<svg.*?</svg>', nav, re.S)
    return {
        'gate': one(r'<script id="tag-074">.*?</script>', src, name + ' tag-074'),
        'defs': one(r'<svg width="0" height="0".*?</svg>', src, name + ' gradients'),
        'mark': svgs[0], 'word': svgs[1],
        'footer': one(r'<footer>.*?</footer>', src, name + ' footer'),
    }


BRAND = {
    'exclusiva': dict(parts(EXC, 'exclusiva'), home='/exclusiva', label='Exclusiva Homes', bg='#070908', ink='#F7F3E4', soft='#C9C4B2', dim='#a7a290', gold='#EEDD7A',
                      grad='#EED776,#FBFCA9 52%,#EACD55', head="Montserrat,'Helvetica Neue',Arial,sans-serif", hw='500', fonts='family=Montserrat:wght@400;500;600', mk='2.9rem', wd='8.3rem'),
    'gwin': dict(parts(GWIN, 'gwin'), home='/alexandras-at-gwin', label="Alexandra's at Gwin", bg='#060606', ink='#F6F1E3', soft='#C9C3B1', dim='#a39d8b', gold='#F0CF63',
                 grad='#E7B53C,#FBEE8A 52%,#E0A62B', head="'Playfair Display',Georgia,'Times New Roman',serif", hw='400', fonts='family=Montserrat:wght@400;500;600&family=Playfair+Display:wght@400;500', mk='3.5rem', wd='9.6rem'),
}
BRAND['plaza'] = dict(BRAND['gwin'], **parts(PLAZA, 'plaza'), home='/alexandras-plaza', label="Alexandra's Plaza")

CSS = """body{margin:0}img{max-width:100%}
.skip{position:absolute;left:-9999px;top:0;z-index:200;background:var(--bg);color:var(--gold);padding:14px 22px}.skip:focus{left:12px;top:12px}
*{box-sizing:border-box;min-width:0}
html,body{background:var(--bg)}html{font-size:max(16px,.9vw);scroll-behavior:smooth}
body{color:var(--ink);font:500 1.06rem/1.55 Montserrat,'Helvetica Neue',Arial,sans-serif;overflow-x:clip}
a{color:inherit}:focus-visible{outline:2px solid var(--gold);outline-offset:4px}
h1,h2,h3{font-family:var(--head);font-weight:var(--hw);margin:0;text-wrap:balance;letter-spacing:-.018em}
h1{font-size:clamp(2.3rem,4.6vw,4.6rem);line-height:1.06;margin-bottom:20px}
h2{font-size:clamp(1.9rem,3.3vw,3.3rem);line-height:1.1;margin-bottom:18px}
h3{font-size:clamp(1.25rem,1.6vw,1.6rem);line-height:1.2;margin-bottom:8px}
p{margin:0 0 16px}section p{color:var(--soft);max-width:36em}
.cta{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 28px;background:linear-gradient(95deg,var(--grad));color:#14120a;font-weight:600;text-decoration:none;border:0;font:600 1.06rem/1.2 Montserrat,Arial,sans-serif;cursor:pointer;transition:filter .2s}.cta:hover{filter:brightness(1.08)}
.lk2{color:var(--gold);min-height:48px;display:inline-flex;align-items:center;font-weight:600;text-underline-offset:5px}
.go{display:flex;flex-wrap:wrap;align-items:center;gap:12px 28px;margin-top:26px}
nav{position:relative;z-index:6;display:flex;align-items:center;gap:1.6rem;padding-block:1.3rem}
nav .home{display:flex;align-items:center;gap:1rem;text-decoration:none;min-height:48px;margin-right:auto}
nav .mk{width:var(--mk);flex:none}nav .wd{width:var(--wd);flex:none}nav svg{display:block;width:100%;height:auto;overflow:visible}
nav a{text-decoration:none;font-weight:600;min-height:48px;display:flex;align-items:center;text-shadow:0 1px 12px #000a}nav a:hover{color:var(--gold)}
.crumb{position:relative;z-index:5;font-size:.9rem;color:var(--soft)}.crumb ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:0 10px}.crumb li{display:flex;align-items:center;gap:10px;min-height:44px}.crumb li+li::before{content:'/';color:var(--dim)}.crumb a{min-height:44px;display:flex;align-items:center;text-underline-offset:4px}
.hero{position:relative;min-height:max(92svh,640px);display:flex;flex-direction:column;isolation:isolate;overflow:hidden;padding-inline:var(--g)}
.pic{position:absolute;z-index:-1;top:0;right:0;width:74%;height:100%;overflow:hidden;-webkit-mask:linear-gradient(90deg,#0000,#000 36%);mask:linear-gradient(90deg,#0000,#000 36%)}
.pic img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pic::after{content:'';position:absolute;inset:0;background:linear-gradient(color-mix(in srgb,var(--bg) 70%,#0000),#0000 24%),linear-gradient(0deg,var(--bg) 3%,#0000 40%)}
.drift img{animation:drift 26s ease-in-out infinite alternate}@keyframes drift{from{transform:scale(1.01)}to{transform:scale(1.07) translateX(-1.2%)}}
.js .lights .o{opacity:0;transition:opacity 2.2s cubic-bezier(.3,.1,.2,1)}.js .lights.lit .o{opacity:1}
.say{margin-block:auto;padding-block:24px 34px;max-width:36rem}.say p{color:var(--soft);font-size:1.1rem;max-width:27em;margin-bottom:28px}
.glance{list-style:none;margin:0 calc(-1*var(--g));padding:20px var(--g) 26px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px 28px;border-top:1px solid var(--line);background:linear-gradient(#0000,var(--bg) 40%)}
.glance b{display:block;font-weight:600;font-size:1.2rem;color:var(--gold);line-height:1.3}.glance span{font-size:.94rem;color:var(--soft)}
.pad{padding:clamp(64px,8vw,130px) var(--g) 0}.last{padding-bottom:clamp(64px,8vw,130px)}
.two{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(28px,5vw,90px);align-items:center}.two.even{grid-template-columns:repeat(2,minmax(0,1fr));align-items:start}
.two figure,.shots figure{margin:0}.two figure img{width:100%;height:auto;display:block}figcaption{padding-top:12px;color:var(--soft);font-size:.94rem}
.list{list-style:none;margin:26px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px clamp(22px,4vw,64px)}.list li{border-top:1px solid var(--line);padding-top:16px;color:var(--soft)}.list b{display:block;color:var(--ink);font-weight:600;font-size:1.1rem;margin-bottom:4px}
.list.big b{color:var(--gold);font-size:clamp(1.2rem,1.6vw,1.6rem);font-weight:500;line-height:1.25}.list.duo{grid-template-columns:repeat(2,minmax(0,1fr))}
.facts{display:grid;grid-template-columns:minmax(7.5rem,.5fr) minmax(0,1fr);margin:0}.facts dt,.facts dd{margin:0;padding:13px 0;border-top:1px solid var(--line)}.facts dt{color:var(--dim);padding-right:18px}
.ba{position:relative;aspect-ratio:16/9;overflow:hidden;--x:50%;touch-action:pan-y}.ba img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.ba .top{clip-path:inset(0 calc(100% - var(--x)) 0 0)}.ba i{position:absolute;top:0;bottom:0;left:var(--x);width:2px;margin-left:-1px;background:var(--gold);pointer-events:none}.ba i::after{content:'';position:absolute;top:50%;left:50%;width:46px;height:46px;translate:-50% -50%;border-radius:50%;border:2px solid var(--gold);background:color-mix(in srgb,var(--bg) 70%,#0000)}
.ba span{position:absolute;bottom:16px;padding:6px 14px;background:color-mix(in srgb,var(--bg) 78%,#0000);font-weight:600;font-size:.94rem;pointer-events:none}.ba .l{left:16px}.ba .r{right:16px}.ba input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:ew-resize}.ba:has(input:focus-visible){outline:2px solid var(--gold);outline-offset:4px}
.shots{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(20px,2vw,32px) clamp(12px,1.4vw,24px);margin-top:26px}.shots figure{grid-column:span 2}.shots figure.w{grid-column:span 3}.shots img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(20px,3vw,48px);margin-top:26px}.cards a{text-decoration:none;display:block}.cards .im{overflow:hidden;aspect-ratio:16/10}.cards img{display:block;width:100%;height:100%;object-fit:cover;transition:transform .9s cubic-bezier(.2,.6,.2,1)}.cards a:hover img{transform:scale(1.03)}.cards h3{margin-top:16px}.cards span{color:var(--soft)}.cards em{font-style:normal;color:var(--gold);font-weight:600}
form{display:grid;gap:12px}form label{font-weight:600;font-size:.94rem;display:grid;gap:6px}form input,form textarea{width:100%;min-height:54px;padding:14px 16px;background:#ffffff0d;border:1px solid var(--line);border-radius:0;color:var(--ink);font:500 1.06rem/1.4 Montserrat,Arial,sans-serif}form .cta{justify-self:start;margin-top:6px}.consent{font-size:.9rem;margin:0}
footer{display:flex;flex-wrap:wrap;justify-content:space-between;gap:34px 60px;padding:44px var(--g) 34px;border-top:1px solid var(--line);font-size:.95rem;color:var(--soft)}.fl{display:flex;gap:20px;align-items:center}.fl svg{width:4rem;flex:none;overflow:visible}.fl p{margin:0}.ln{display:flex;flex-wrap:wrap;gap:0 26px;max-width:40rem}.ln a{min-height:48px;display:flex;align-items:center;text-decoration:none}.ln a:hover{color:var(--gold)}
.note{text-align:center;padding:14px 20px calc(18px + env(safe-area-inset-bottom,0px));font-size:.88rem;color:var(--dim)}
.js [data-r]{opacity:0;transform:translateY(22px);transition:opacity .9s cubic-bezier(.2,.6,.2,1),transform .9s cubic-bezier(.2,.6,.2,1);transition-delay:calc(var(--i,0)*90ms)}.js [data-r].v{opacity:1;transform:none}
@media(max-width:820px){nav{padding-block:12px;gap:1rem}nav .mk{width:42px}nav .wd{width:104px}nav .home{gap:.6rem}nav .ph,nav .lang{font-size:.94rem;white-space:nowrap}
.pic{width:100%;height:min(56%,29rem);-webkit-mask:linear-gradient(#000 60%,#0000);mask:linear-gradient(#000 60%,#0000)}.pic::after{background:linear-gradient(color-mix(in srgb,var(--bg) 72%,#0000),#0000 34%)}
.hero{min-height:0}.crumb{text-shadow:0 1px 10px #000}.say{margin-top:0;padding-block:min(56vw,19rem) 24px}.say p{font-size:1.03rem;margin-bottom:22px}.say .cta{width:100%;padding:0 12px}
.glance{grid-template-columns:repeat(2,minmax(0,1fr))}.two,.two.even{grid-template-columns:minmax(0,1fr)}.list,.list.duo{grid-template-columns:minmax(0,1fr)}.shots figure,.shots figure.w{grid-column:span 6}.cards{grid-template-columns:minmax(0,1fr)}.go .cta,form .cta{width:100%;justify-self:stretch}}
@media(max-width:440px){nav .wd{display:none}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.drift img{animation:none}.js .lights .o,.js [data-r]{transition:none}}
@view-transition{navigation:auto}"""

JS = """{const D=document.documentElement,$$=s=>[...document.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const li=document.querySelector('.lights');if(li){const o=li.querySelector('.o'),go=()=>setTimeout(()=>li.classList.add('lit'),calm?0:450);if(o.complete)go();else{o.onload=go;o.onerror=go}}
const els=$$('[data-r]');if(calm||!('IntersectionObserver' in window))els.forEach(e=>e.classList.add('v'));else{const io=new IntersectionObserver(a=>a.forEach(e=>{if(e.isIntersecting){e.target.classList.add('v');io.unobserve(e.target)}}),{threshold:.12});els.forEach(e=>io.observe(e))}
$$('.ba').forEach(b=>{const r=b.querySelector('input'),set=()=>b.style.setProperty('--x',r.value+'%');r.addEventListener('input',set);set()});
$$('[data-cta]').forEach(a=>a.addEventListener('click',()=>{if(window.gtag)gtag('event','cta_click',{button:a.textContent.trim(),pressed_at:'TAG-'+a.dataset.cta})}));
const f=document.querySelector('#ask');if(f)f.addEventListener('submit',async e=>{if(!window.fetch)return;e.preventDefault();const b=f.querySelector('button');b.disabled=true;b.textContent=f.dataset.sending;
try{const r=await fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}});if(!r.ok)throw 0;const d=document.createElement('div');d.setAttribute('role','status');const h=document.createElement('h3'),p=document.createElement('p');h.textContent=f.dataset.done;p.textContent=f.dataset.next;d.append(h,p);f.replaceWith(d);if(window.gtag)gtag('event','generate_lead',{form:'plaza-suite'})}catch(x){f.submit()}})}"""

FOOT_ES = {'The Acuña Organizations': 'The Acuña Organizations', 'Our story': 'Nuestra historia', 'Privacy': 'Privacidad', 'Terms': 'Términos', 'Your privacy choices': 'Sus opciones de privacidad'}


def e(s):
    return html.escape(s, quote=True)


def pic(base, alt, sizes, cls='', eager=False):
    """a photo with its phone copy beside it"""
    from PIL import Image
    f = Image.open('.' + base + '-hd.webp').size
    s = Image.open('.' + base + '-hd-m.webp').size
    return (f'<img{" class=" + chr(34) + cls + chr(34) if cls else ""} src="{base}-hd.webp" srcset="{base}-hd-m.webp {s[0]}w, {base}-hd.webp {f[0]}w" sizes="{sizes}" '
            f'alt="{e(alt)}" width="{f[0]}" height="{f[1]}"' + (' fetchpriority="high">' if eager else ' loading="lazy">'))


def plain(src, alt):
    from PIL import Image
    w, h = Image.open('.' + src).size
    return f'<img src="{src.replace(" ", "%20")}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy">'


def shot(img, cap, wide=False, i=0):
    return f'<figure{" class=" + chr(34) + "w" + chr(34) if wide else ""} data-r style="--i:{i}">{img}<figcaption>{cap}</figcaption></figure>'


def ul(items, cls=''):
    return f'<ul class="list{" " + cls if cls else ""}" data-r>' + ''.join(f'<li><b>{b}</b>{t}</li>' for b, t in items) + '</ul>'


def dl(items):
    return '<dl class="facts" data-r>' + ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in items) + '</dl>'


def call(label, key, href=TEL):
    ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    return f'<a class="cta" data-cta="{key}" href="{href}"{ext}>{label}</a>'


# ---------------------------------------------------------------- the homes
HOMES = {
    '3618': dict(slug='3618-satellite', street='3618 Satellite St', short='3618 Satellite', price=269000, sf='1,503', year='2026', garage=False, warranty=('2-10 builder warranty', 'Garantía 2-10 del constructor'), alt=('3618 Satellite St, Edinburg, at dusk with the lights on', '3618 Satellite St, Edinburg, al anochecer con las luces encendidas')),
    '3563': dict(slug='3563-las-brisas', street='3563 Las Brisas St', short='3563 Las Brisas', price=241000, sf='1,348', year='2026', garage=True, warranty=('2-10 builder warranty', 'Garantía 2-10 del constructor'), alt=('3563 Las Brisas St, Edinburg, at dusk with the lights on', '3563 Las Brisas St, Edinburg, al anochecer con las luces encendidas')),
    '3613': dict(slug='3613-las-brisas', street='3613 Las Brisas St', short='3613 Las Brisas', price=209500, sf='1,136', year='2025', garage=True, warranty=('1-year builder warranty', 'Garantía de 1 año del constructor'), alt=('3613 Las Brisas St, Edinburg, at dusk with the lights on', '3613 Las Brisas St, Edinburg, al anochecer con las luces encendidas')),
}

HOUSE_WORDS = {
    '3618': {
        'en': ('The porch tells you how it was built.', ['A heavy timber truss sits over the front door, on timber posts. It is the first thing you see from the street.',
               'Inside, the bedrooms are split, so the main bedroom has its own side of the house. It has a walk-in closet and its own bath with two sinks. Tile floors, granite counters and high ceilings carry through.']),
        'es': ('El porche le dice cómo está construida.', ['Sobre la puerta de entrada hay una armadura de madera gruesa, apoyada en postes de madera. Es lo primero que se ve desde la calle.',
               'Adentro, las recámaras están separadas, así que la principal tiene su propio lado de la casa, con vestidor y baño propio de dos lavabos. Los pisos son de loseta, las cubiertas de granito y los techos altos.'])},
    '3563': {
        'en': ('Hardiplank, timber and stone.', ['This is the one with the board siding. White Hardiplank, dark trim, timber posts set on stone, and a covered porch that runs across the front.',
               'Inside, the bedrooms are split, so the main bedroom has its own side of the house. It has a walk-in closet and its own bath with two sinks. Tile floors, granite counters and high ceilings carry through, and there is a one-car garage.']),
        'es': ('Hardiplank, madera y piedra.', ['Esta es la casa con fachada de tablas. Hardiplank blanco, molduras oscuras, postes de madera sobre bases de piedra y un porche techado al frente.',
               'Adentro, las recámaras están separadas, así que la principal tiene su propio lado de la casa, con vestidor y baño propio de dos lavabos. Los pisos son de loseta, las cubiertas de granito y los techos altos. Tiene cochera para un carro.'])},
    '3613': {
        'en': ('You can see inside the walls of this one.', ['We photographed 3613 Las Brisas while the frame was still open. Those pictures stay up because the frame is the part nobody sees once a house is done, and it is the part that has to last.',
               'Finished, it is stucco with stone at the base. The kitchen and living area are open to each other. The main bedroom has a walk-in closet and its own bath with two sinks. Tile floors, granite counters, high ceilings and a one-car garage.']),
        'es': ('De esta casa puede ver lo que hay detrás de las paredes.', ['Fotografiamos 3613 Las Brisas cuando la estructura todavía estaba abierta. Dejamos esas fotos a la vista porque la estructura es lo que nadie ve cuando la casa está terminada, y es lo que tiene que durar.',
               'Ya terminada, es de estuco con piedra en la base. La cocina y la sala comparten un solo espacio abierto. La recámara principal tiene vestidor y baño propio de dos lavabos. Pisos de loseta, cubiertas de granito, techos altos y cochera para un carro.'])},
}


def money(n):
    return '${:,}'.format(n)


def home_page(k, L):
    h, en = HOMES[k], L == 'en'
    base = '/images/exclusiva/' + h['slug']
    t = lambda a, b: a if en else b
    callto = t(f'Call about {h["short"]}', f'Llame por {h["short"]}')
    hero = (f'<div class="pic lights" aria-hidden="true">{pic(base + "-off", "", "(max-width:820px) 100vw, 74vw", eager=True)}{pic(base + "-on", "", "(max-width:820px) 100vw, 74vw", "o", True)}</div>')
    say = (f'<h1>{h["street"]}, Edinburg.</h1><p>' + t(f'A new three-bedroom home built by the Acuña family. {money(h["price"])}, with owner financing available.',
           f'Una casa nueva de tres recámaras, construida por la familia Acuña. {money(h["price"])}, con financiamiento directo del dueño disponible.') + f'</p>{call(callto, "top")}')
    glance = [(money(h['price']), t('Owner financing available', 'Con financiamiento del dueño')), (t('3 beds, 2 baths', '3 recámaras, 2 baños'), t('Bedrooms split', 'Recámaras separadas') if k != '3613' else t('Open kitchen and living', 'Cocina y sala abiertas')),
              (h['sf'] + t(' sq ft', ' pies²'), t(f'Built in {h["year"]}', f'Construida en {h["year"]}')), (t('Appliances included', 'Aparatos incluidos'), t('Fridge, stove, washer, dryer', 'Refrigerador, estufa, lavadora, secadora'))]
    head, paras = HOUSE_WORDS[k][L]
    words = f'<div data-r><h2>{head}</h2>' + ''.join(f'<p>{p}</p>' for p in paras) + '</div>'
    frame = '/images/exclusiva/film-hd/'
    if k == '3613':
        house = (f'<section class="pad"><div class="two even">{words}<div data-r style="--i:2"><h3>' + t('Framed, then finished', 'En estructura y terminada') + '</h3><p>' + t('The same house from the same side.', 'La misma casa, desde el mismo lado.') + '</p>'
                 f'<div class="ba"><img src="{frame}d-72.webp" alt="{t("3613 Las Brisas finished at sunset", "3613 Las Brisas terminada, al atardecer")}" loading="lazy"><img class="top" src="{frame}d-00.webp" alt="{t("3613 Las Brisas as an open plywood frame", "3613 Las Brisas cuando era solo estructura de madera")}" loading="lazy"><i></i><span class="l">{t("Framed", "Estructura")}</span><span class="r">{t("Finished", "Terminada")}</span><input type="range" min="0" max="100" value="50" aria-label="{t("Compare the frame with the finished house", "Compare la estructura con la casa terminada")}"></div></div></div>'
                 + '<div class="shots">' + shot(plain('/images/lot4/lot4-framing-01.webp', t('3613 Las Brisas framed, seen from the front', '3613 Las Brisas en estructura, vista de frente')), t('The front, framed and decked.', 'El frente, con estructura y techo de madera.'))
                 + shot(plain('/images/lot4/lot4-framing-02.webp', t('3613 Las Brisas framed, seen from the side', '3613 Las Brisas en estructura, vista de lado')), t('The side, with the rafters still showing over the garage.', 'El costado, con las vigas todavía a la vista sobre la cochera.'), i=1)
                 + shot(plain('/images/lot4/lot4-overhead.webp', t('The roof deck of 3613 Las Brisas from above', 'El techo de 3613 Las Brisas desde arriba')), t('The roof deck from above, before the shingles.', 'El techo desde arriba, antes de las tejas.'), i=2) + '</div></section>')
        build = ''
    else:
        house = f'<section class="pad two">{"<figure data-r>" + pic(base + "-on", h["alt"][0 if en else 1], "(max-width:820px) 100vw, 55vw") + "</figure>"}{words}</section>'
        from PIL import Image
        fw, fh = Image.open('.' + frame + 'frame-street.webp').size
        build = ('<section class="pad two"><div data-r><h2>' + t('Ask us what is behind the drywall.', 'Pregúntenos qué hay detrás de las paredes.') + '</h2><p>' + t('A homeowner carries every repair and every system that was rushed the season it went in. So the care goes where nobody looks: sealed properly, framed properly, closed up by people who were given the time to do it right.',
                 'El dueño de una casa carga con cada reparación y con todo lo que se hizo a la carrera. Por eso el cuidado va donde nadie mira: bien sellada, bien armada y cerrada por gente que tuvo el tiempo de hacerlo bien.') + '</p><p>'
                 + t('This photo is 3613 Las Brisas, another of our homes, with its frame still open.', 'Esta foto es de 3613 Las Brisas, otra de nuestras casas, cuando la estructura todavía estaba abierta.') + f'</p><a class="lk2" href="{t("", "/es")}/exclusiva/3613-las-brisas">' + t('See 3613 framed and finished', 'Vea 3613 en estructura y terminada') + '</a></div>'
                 f'<figure data-r style="--i:2"><img src="{frame}frame-street.webp" srcset="{frame}frame-street-m.webp 1280w, {frame}frame-street.webp {fw}w" sizes="(max-width:820px) 100vw, 45vw" alt="{t("3613 Las Brisas St framed and decked, with a ladder on the wall and lumber in the yard", "3613 Las Brisas St en estructura, con una escalera en la pared y madera en el patio")}" width="{fw}" height="{fh}" loading="lazy"></figure></section>')
    buy = ('<section class="pad"><h2 data-r>' + t('Two ways to buy it.', 'Dos maneras de comprarla.') + '</h2>' + ul([
        (t('Owner financing', 'Financiamiento directo del dueño'), t('You make your payments to the seller instead of to a bank. Call and ask what the down payment, the rate and the length would look like for you.', 'Usted le paga al vendedor en lugar de pagarle a un banco. Llame y pregunte cómo quedarían el enganche, la tasa y el plazo en su caso.')),
        (t('A traditional loan', 'Un préstamo tradicional'), t('Bring your own lender and we put $5,000 toward your closing costs.', 'Traiga su propio banco y nosotros ponemos $5,000 para sus gastos de cierre.'))], 'big duo') + f'<div class="go">{call(t("Call and ask about financing", "Llame y pregunte por el financiamiento"), "financing")}</div></section>')
    comes = [(t('Kitchen and laundry', 'Cocina y lavandería'), t('Fridge, smooth-top electric stove, washer and dryer stay with the house.', 'El refrigerador, la estufa eléctrica, la lavadora y la secadora se quedan con la casa.')),
             (t('Yard', 'Patio'), t('Fully fenced, landscaped, with a sprinkler system.', 'Totalmente cercado, con jardín y sistema de riego.')),
             (t('Cooling and heat', 'Clima'), t('Central air and heat, with ceiling fans.', 'Aire y calefacción central, con ventiladores de techo.')),
             (t('Floors and counters', 'Pisos y cubiertas'), t('Tile floors and granite counters.', 'Pisos de loseta y cubiertas de granito.')),
             (t('Parking', 'Estacionamiento'), t('One-car garage and a concrete driveway.', 'Cochera para un carro y entrada de concreto.') if h['garage'] else t('A wide concrete driveway.', 'Entrada amplia de concreto.')),
             (t('Warranty', 'Garantía'), h['warranty'][0 if en else 1] + '.')]
    inc = '<section class="pad"><h2 data-r>' + t('What comes with it.', 'Lo que incluye.') + '</h2>' + ul(comes) + '</section>'
    maps = 'https://www.google.com/maps/search/?api=1&amp;query=' + h['street'].replace('Satellite', 'Satelite').replace(' ', '+') + '+Edinburg+TX+78542'
    spell = '' if k != '3618' else '<p>' + t('Some maps and listings spell the street Satelite, with one L. It is the same house.', 'Algunos mapas y anuncios escriben la calle como Satelite, con una sola L. Es la misma casa.') + '</p>'
    where = ('<section class="pad two even"><div data-r><h2>' + t('Where it is.', 'Dónde está.') + '</h2><p>' + t('Off Mile 19 Road, between Doolittle and Kenyon.', 'Por Mile 19 Road, entre Doolittle y Kenyon.') + f'</p>{spell}<a class="lk2" href="{maps}" target="_blank" rel="noopener">' + t('Open it in Google Maps', 'Ábrala en Google Maps') + '</a></div>'
             + dl([(t('Address', 'Dirección'), h['street'] + ', Edinburg, TX 78542'), (t('Neighborhood', 'Colonia'), 'Monte Real'), (t('Schools', 'Escuelas'), 'Monte Cristo Elementary, Betty Harwell Middle, Economedes High' + t('. Confirm with the district before you buy.', '. Confirme con el distrito antes de comprar.')), (t('Built by', 'Construida por'), 'Exclusiva Homes')]) + '</section>')
    cards = ''
    for o in HOMES:
        if o != k:
            g = HOMES[o]
            cards += (f'<a data-r href="{t("", "/es")}/exclusiva/{g["slug"]}"><div class="im">{pic("/images/exclusiva/" + g["slug"] + "-on", g["alt"][0 if en else 1], "(max-width:820px) 100vw, 45vw")}</div><h3>{g["street"]}</h3><em>{money(g["price"])}</em> <span>' + t(f'3 beds, 2 baths, {g["sf"]} sq ft', f'3 recámaras, 2 baños, {g["sf"]} pies²') + '</span></a>')
    others = '<section class="pad last"><h2 data-r>' + t('The other two for sale.', 'Las otras dos en venta.') + f'</h2><div class="cards">{cards}</div></section>'
    addr = {'@type': 'PostalAddress', 'streetAddress': h['street'], 'addressLocality': 'Edinburg', 'addressRegion': 'TX', 'postalCode': '78542', 'addressCountry': 'US'}
    ld = {'@type': 'RealEstateListing', 'mainEntity': {'@type': 'Offer', 'price': h['price'], 'priceCurrency': 'USD', 'availability': 'https://schema.org/InStock', 'seller': {'@id': SITE + '/exclusiva#exclusiva'},
          'itemOffered': {'@type': 'SingleFamilyResidence', 'name': f'{h["street"]}, Edinburg, TX', 'address': addr, 'numberOfBedrooms': 3, 'numberOfBathroomsTotal': 2, 'yearBuilt': int(h['year']), 'floorSize': {'@type': 'QuantitativeValue', 'value': int(h['sf'].replace(',', '')), 'unitCode': 'FTK'}, 'image': SITE + base + '-on-hd.webp', 'telephone': '+1-956-381-0055'}}}
    return dict(brand='exclusiva', path=f'/exclusiva/{h["slug"]}', crumb=h['street'], tag=f'exclusiva-{k}', og=f'/images/exclusiva/og-{h["slug"]}.jpg', ld=ld,
                title=t(f'{h["street"]}, Edinburg TX | New Home, Owner Financing', f'{h["street"]}, Edinburg TX | Casa nueva, financiamiento del dueño'),
                desc=t(f'New 3-bedroom, 2-bath home at {h["street"]} in Edinburg, Texas. {h["sf"]} sq ft, {money(h["price"])}, owner financing available, appliances included. Built by Exclusiva Homes.',
                       f'Casa nueva de 3 recámaras y 2 baños en {h["street"]}, Edinburg, Texas. {h["sf"]} pies cuadrados, {money(h["price"])}, financiamiento directo del dueño disponible y electrodomésticos incluidos.'),
                body=(hero, say, glance), sections=house + buy + inc + build + where + others)


# ---------------------------------------------------------------- Gwin
G = '/images/gwin/gwin-'


def gwin_story(t):
    return ('<section class="pad two"><figure data-r>' + pic(G + 'lawn', t('The cabin and the pool deck seen from the lawn', 'La cabaña y la terraza de la alberca vistas desde el jardín'), '(max-width:820px) 100vw, 55vw') + '</figure><div data-r style="--i:2"><h2>' + t('A father wanted this land for sixty years.', 'Un padre quiso esta tierra durante sesenta años.') + '</h2><p>'
            + t('His son, Robert Acuña, made it real. Alexandra\'s at Gwin was the first property to carry the name of Robert\'s only daughter, and the family still owns it and runs it.', 'Su hijo, Robert Acuña, lo hizo realidad. Alexandra\'s at Gwin fue la primera propiedad que llevó el nombre de la única hija de Robert, y la familia sigue siendo la dueña y la que la atiende.') + '</p><a class="lk2" href="/about">' + t('Read our story', 'Nuestra historia (en inglés)') + '</a></div></section>')


def gwin_where(t, cta):
    maps = 'https://www.google.com/maps/search/?api=1&amp;query=4004+N+Gwin+Rd+Edinburg+TX+78542'
    return ('<section class="pad last two even"><div data-r><h2>' + t('Where it is.', 'Dónde está.') + '</h2><p>' + t('Private acreage in Edinburg, minutes from the city.', 'Un terreno privado en Edinburg, a minutos de la ciudad.') + f'</p><div class="go">{cta}<a class="lk2" href="{maps}" target="_blank" rel="noopener">' + t('Open in Google Maps', 'Abrir en Google Maps') + '</a></div></div>'
            + dl([(t('Address', 'Dirección'), '4004 N Gwin Rd, Edinburg, TX 78542'), (t('Phone', 'Teléfono'), f'<a href="{TEL}">(956) 381-0055</a>'), (t('Run by', 'Atendido por'), t('The Acuña family, who own it', 'La familia Acuña, dueña del lugar'))]) + '</section>')


def gwin_page(k, L):
    en = L == 'en'
    t = lambda a, b: a if en else b
    slug = {'stay': ('stay', 'hospedaje'), 'events': ('events', 'eventos'), 'rates': ('rates', 'precios')}[k]
    P = lambda x: t('/alexandras-at-gwin/' + {'stay': 'stay', 'events': 'events', 'rates': 'rates'}[x], '/es/alexandras-at-gwin/' + {'stay': 'hospedaje', 'events': 'eventos', 'rates': 'precios'}[x])
    book = call(t('Book on Airbnb', 'Reserve en Airbnb'), 'book', AIR)
    date = call(t('Call to book your date', 'Llame para apartar su fecha'), 'date')
    if k == 'stay':
        crumb = t('Stays', 'Hospedaje')
        hero_img = pic(G + 'aerial', '', '(max-width:820px) 100vw, 74vw', eager=True)
        h1, sub, cta = t('A cabin and a pool in Edinburg, all yours.', 'Una cabaña con alberca en Edinburg, solo para ustedes.'), t('Private stays at Alexandra\'s at Gwin. $412 a night, up to 7 guests.', 'Hospedaje privado en Alexandra\'s at Gwin. $412 por noche, hasta 7 huéspedes.'), book
        glance = [(t('$412 a night', '$412 por noche'), t('The whole cabin', 'La cabaña completa')), (t('Up to 7 guests', 'Hasta 7 huéspedes'), t('Family or friends', 'Familia o amigos')), (t('Pool and deck', 'Alberca y terraza'), t('Yours for the stay', 'Suyas durante su estancia')), ('Airbnb', t('Dates and booking', 'Fechas y reservaciones'))]
        title, desc = t("Private Cabin with Pool in Edinburg TX | Alexandra's at Gwin", "Cabaña privada con alberca en Edinburg TX | Alexandra's at Gwin"), t('Stay at a private cabin with a pool in Edinburg, Texas. $412 a night for up to 7 guests, the full cabin, the pool and part of the acreage. Book on Airbnb.', 'Hospédese en una cabaña privada con alberca en Edinburg, Texas. $412 por noche para hasta 7 huéspedes: la cabaña completa, la alberca y parte del terreno. Reserve en Airbnb.')
        body = ('<section class="pad"><div data-r><h2>' + t('Log beams, a fireplace, and the pool outside.', 'Vigas de madera, chimenea y la alberca afuera.') + '</h2><p>' + t('You get the full cabin, the pool, and part of the acreage around it. The living room sits under open log beams, with a fireplace below the screen.', 'La cabaña completa es suya, con la alberca y parte del terreno. La sala está bajo vigas de madera a la vista, con una chimenea debajo de la pantalla.') + '</p></div><div class="shots">'
                + shot(pic(G + 'living', t('The cabin living room, log beams overhead and a fireplace below the mounted screen', 'La sala de la cabaña, con vigas de madera y chimenea debajo de la pantalla'), '(max-width:820px) 100vw, 45vw'), t('The living room.', 'La sala.'), True)
                + shot(pic(G + 'bed', t('A bedroom with a carved four-poster bed under open wood beams', 'Una recámara con cama tallada de cuatro postes bajo vigas de madera'), '(max-width:820px) 100vw, 45vw'), t('A bedroom, with a carved four-poster bed.', 'Una recámara, con cama tallada de cuatro postes.'), True, 1)
                + shot(plain('/images/preview (5).webp', t('A second bedroom with a black dresser and mirror beneath the beams', 'Otra recámara con cómoda negra y espejo bajo las vigas')), t('Another bedroom, same beams.', 'Otra recámara, con las mismas vigas.'))
                + shot(plain('/images/gwin/gwin-bath-02.webp', t('A bathroom with a walk-in shower and a granite counter', 'Un baño con regadera y cubierta de granito')), t('The bath, with a walk-in shower.', 'El baño, con regadera amplia.'), i=1)
                + shot(pic(G + 'pool', t('The pool from the deck corner, with the red barn and the oaks beyond', 'La alberca vista desde la terraza, con el granero rojo y los encinos al fondo'), '(max-width:820px) 100vw, 30vw'), t('The pool, with the red barn behind it.', 'La alberca, con el granero rojo al fondo.'), i=2) + '</div></section>'
                + '<section class="pad"><h2 data-r>' + t('How a stay works.', 'Cómo funciona.') + '</h2>' + ul([(t('Pick your dates', 'Elija sus fechas'), t('The calendar is on Airbnb.', 'El calendario está en Airbnb.')), (t('See the full price', 'Vea el precio completo'), t('Airbnb shows the total, with any fees and taxes, before you pay.', 'Airbnb le muestra el total, con cargos e impuestos, antes de pagar.')), (t('Planning a party or a wedding?', '¿Piensa en una fiesta o una boda?'), t('Events have their own rate, and it gives you the whole property for the day.', 'Los eventos tienen su propio precio, que incluye toda la propiedad por el día.') + f' <a class="lk2" href="{P("events")}">' + t('See events', 'Vea eventos') + '</a>')]) + '</section>'
                + gwin_story(t) + gwin_where(t, book))
        offer = [{'@type': 'Offer', 'name': 'Private stay', 'price': 412, 'priceCurrency': 'USD', 'url': AIR}]
    elif k == 'events':
        crumb = t('Events', 'Eventos')
        hero_img = pic(G + 'pavilion', '', '(max-width:820px) 100vw, 74vw', eager=True)
        h1, sub, cta = t('An event venue in Edinburg, under the oaks.', 'Un lugar para eventos en Edinburg, bajo los encinos.'), t('Weddings, birthdays, graduations. The whole property for the day, cabin included, for $1,440.', 'Bodas, cumpleaños, graduaciones. Toda la propiedad por un día, con la cabaña incluida, por $1,440.'), date
        glance = [(t('$1,440 a day', '$1,440 por día'), t('One price for the property', 'Un precio por toda la propiedad')), (t('Covered pavilion', 'Pabellón techado'), t('Concrete floor, steel roof', 'Piso de concreto, techo de acero')), (t('Cabin included', 'Cabaña incluida'), t('A place to get ready', 'Un lugar para arreglarse')), (t('Pool and deck', 'Alberca y terraza'), t('Part of the property', 'Parte de la propiedad'))]
        title, desc = t("Event Venue in Edinburg TX, $1,440 a Day | Alexandra's at Gwin", "Lugar para eventos en Edinburg TX, $1,440 por día | Alexandra's at Gwin"), t('An outdoor event venue in Edinburg, Texas for weddings, birthdays and graduations. The whole property for $1,440 a day: covered pavilion, pool, deck and cabin. Call (956) 381-0055.', 'Lugar para eventos al aire libre en Edinburg, Texas: bodas, cumpleaños y graduaciones. Toda la propiedad por $1,440 al día, con pabellón techado, alberca, terraza y cabaña. Llame al (956) 381-0055.')
        body = ('<section class="pad"><div data-r><h2>' + t('The pavilion stands around a live oak.', 'El pabellón rodea a un encino vivo.') + '</h2><p>' + t('A live oak stands in the middle of the event floor, with the steel cover built around it. The slab gives you level ground for tables and dancing, and the roof gives you shade.', 'Un encino vivo está en medio del piso de eventos, con el techo de acero a su alrededor. El concreto le da un piso parejo para las mesas y el baile, y el techo le da sombra.') + '</p></div><div class="shots">'
                + shot(pic(G + 'pavilion', t('The event slab under its steel cover, a live oak standing in the middle', 'El piso de eventos bajo su techo de acero, con un encino en medio'), '(max-width:820px) 100vw, 45vw'), t('The pavilion and the oak.', 'El pabellón y el encino.'), True)
                + shot(pic(G + 'deck', t('The deck and the cabin, pool on the left', 'La terraza y la cabaña, con la alberca a la izquierda'), '(max-width:820px) 100vw, 45vw'), t('The deck, between the pool and the cabin.', 'La terraza, entre la alberca y la cabaña.'), True, 1)
                + shot(plain('/images/gwin/gwin-12.webp', t('The outdoor kitchen under its own roof, with a smoker beside it', 'La cocina al aire libre bajo su propio techo, con un ahumador al lado')), t('The outdoor kitchen.', 'La cocina al aire libre.'))
                + shot(pic(G + 'bathhouse', t('The restrooms: two red doors under a tin roof', 'Los baños: dos puertas rojas bajo un techo de lámina'), '(max-width:820px) 100vw, 30vw'), t('Restrooms in their own building.', 'Los baños, en su propio edificio.'), i=1)
                + shot(plain('/images/gwin/gwin-07.webp', t('The grounds under the oaks, with the pool, the cabin and the red barn', 'El terreno bajo los encinos, con la alberca, la cabaña y el granero rojo')), t('The grounds.', 'El terreno.'), i=2) + '</div></section>'
                + '<section class="pad"><h2 data-r>' + t('What the day includes.', 'Lo que incluye el día.') + '</h2>' + ul([(t('The whole property', 'Toda la propiedad'), t('Pavilion, pool, deck, grounds and cabin. It is yours for the day.', 'Pabellón, alberca, terraza, terreno y cabaña. Es suya por el día.')), (t('One price', 'Un solo precio'), t('$1,440 a day. If you need something built around your group, call and we price it with you.', '$1,440 por día. Si necesita algo a la medida de su grupo, llame y lo cotizamos con usted.')), (t('A person on the phone', 'Una persona al teléfono'), t('Tell us the date, the kind of event and about how many people. We tell you if the day is open.', 'Díganos la fecha, el tipo de evento y más o menos cuántas personas. Le decimos si el día está libre.'))]) + f'<div class="go"><a class="lk2" href="{P("rates")}">' + t('Compare all the rates', 'Compare todos los precios') + '</a></div></section>'
                + gwin_story(t) + gwin_where(t, date))
        offer = [{'@type': 'Offer', 'name': 'Events and celebrations', 'price': 1440, 'priceCurrency': 'USD'}]
    else:
        crumb = t('Rates', 'Precios')
        hero_img = pic(G + 'lawn', '', '(max-width:820px) 100vw, 74vw', eager=True)
        h1, sub, cta = t('What it costs to have Gwin.', 'Cuánto cuesta tener Gwin.'), t('$412 a night to stay. $1,440 a day for an event. Groups are priced with you on the phone.', '$412 por noche para hospedarse. $1,440 por día para un evento. Los grupos se cotizan con usted por teléfono.'), call(t('Call (956) 381-0055', 'Llame al (956) 381-0055'), 'top')
        glance = [(t('$412 a night', '$412 por noche'), t('Private stay', 'Hospedaje privado')), (t('$1,440 a day', '$1,440 por día'), t('Events and celebrations', 'Eventos y celebraciones')), (t('Call for pricing', 'Llame para cotizar'), t('Group getaways', 'Viajes en grupo')), ('Edinburg, TX', '4004 N Gwin Rd')]
        title, desc = t("Rates | Alexandra's at Gwin, Cabin and Event Venue in Edinburg TX", "Precios | Alexandra's at Gwin, cabaña y lugar para eventos en Edinburg TX"), t("Rates at Alexandra's at Gwin in Edinburg, Texas: $412 a night for the cabin and pool, up to 7 guests; $1,440 a day for events with the whole property; groups by phone.", "Precios de Alexandra's at Gwin en Edinburg, Texas: $412 por noche por la cabaña y la alberca, hasta 7 huéspedes; $1,440 por día para eventos con toda la propiedad; grupos por teléfono.")
        def way(name, rows, btn, more=''):
            return f'<div data-r><h3>{name}</h3>' + dl(rows).replace(' data-r', '') + f'<div class="go">{btn}{more}</div></div>'
        R = lambda *v: list(zip([t('Price', 'Precio'), t('Who it fits', 'Para quién'), t('What is yours', 'Qué incluye'), t('How to book', 'Cómo reservar')], v))
        body = ('<section class="pad"><h2 data-r>' + t('Three ways to have it.', 'Tres maneras de disfrutarlo.') + '</h2><div class="rates">'
                + way(t('Private stay', 'Hospedaje privado'), R(t('$412 a night', '$412 por noche'), t('Up to 7 guests', 'Hasta 7 huéspedes'), t('The full cabin, the pool, and part of the acreage', 'La cabaña completa, la alberca y parte del terreno'), 'Airbnb'), book, f'<a class="lk2" href="{P("stay")}">' + t('See the cabin', 'Vea la cabaña') + '</a>')
                + way(t('Events and celebrations', 'Eventos y celebraciones'), R(t('$1,440 a day', '$1,440 por día'), t('Weddings, birthdays, graduations', 'Bodas, cumpleaños, graduaciones'), t('The whole property, cabin included', 'Toda la propiedad, con la cabaña incluida'), t('By phone', 'Por teléfono')), date, f'<a class="lk2" href="{P("events")}">' + t('See the venue', 'Vea el lugar') + '</a>')
                + way(t('Group getaways', 'Viajes en grupo'), R(t('Call for pricing', 'Llame para cotizar'), t('Friends, family, or the company', 'Amigos, familia o la empresa'), t('The whole property, and a package built around your group', 'Toda la propiedad y un paquete a la medida de su grupo'), t('By phone', 'Por teléfono')), call(t('Call about your group', 'Llame por su grupo'), 'groups')) + '</div></section>'
                + '<section class="pad"><h2 data-r>' + t('Before you book.', 'Antes de reservar.') + '</h2>' + ul([(t('A stay or an event?', '¿Hospedaje o evento?'), t('Call and tell us how many are coming and if they are staying the night. We point you to the one that fits.', 'Llame y díganos cuántos vienen y si se quedan a dormir. Le decimos cuál le conviene.')), (t('Fees on a stay', 'Cargos del hospedaje'), t('Airbnb shows the total, with any fees and taxes, before you pay.', 'Airbnb le muestra el total, con cargos e impuestos, antes de pagar.')), (t('Open dates', 'Fechas libres'), t('Stays: the Airbnb calendar. Events and groups: call and we check the day with you.', 'Hospedaje: el calendario de Airbnb. Eventos y grupos: llame y revisamos el día con usted.'))]) + '</section>'
                + gwin_story(t) + gwin_where(t, f'<a class="cta" data-cta="where" href="{TEL}">' + t('Call (956) 381-0055', 'Llame al (956) 381-0055') + '</a>'))
        offer = [{'@type': 'Offer', 'name': 'Private stay, per night', 'price': 412, 'priceCurrency': 'USD', 'url': AIR}, {'@type': 'Offer', 'name': 'Events and celebrations, per day', 'price': 1440, 'priceCurrency': 'USD'}]
    ld = {'@type': 'WebPage', 'about': {'@id': SITE + '/alexandras-at-gwin#gwin'}, 'mainEntity': {'@type': 'OfferCatalog', 'name': "Alexandra's at Gwin", 'itemListElement': offer}}
    return dict(brand='gwin', path='/alexandras-at-gwin/' + slug[0], es='/es/alexandras-at-gwin/' + slug[1], crumb=crumb, tag='gwin-' + k, og=f'/images/gwin/og-gwin-{k}.jpg', ld=ld, title=title, desc=desc,
                body=('<div class="pic drift" aria-hidden="true">' + hero_img + '</div>', f'<h1>{h1}</h1><p>{sub}</p>{cta}', glance), sections=body)


# ---------------------------------------------------------------- the last suite
Z = '/images/plaza/plaza-dec16-'


def suite_page(L):
    en = L == 'en'
    t = lambda a, b: a if en else b
    ask = '<a class="cta" data-cta="top" href="#ask">' + t('Ask about the suite', 'Pregunte por el local') + '</a>'
    glance = [(t('About 550 sq ft', 'Unos 550 pies²'), t('One commercial suite', 'Un local comercial')), (t('1 of 6 left', 'Queda 1 de 6'), t('Five are leased', 'Cinco ya están rentados')), ('W Montecristo', t('Edinburg, on the corridor', 'Edinburg, sobre la avenida')), (t('Owner direct', 'Trato directo'), t('No leasing office', 'Sin intermediarios'))]
    form = (f'<form id="ask" data-r style="--i:2" action="https://formspree.io/f/meajpeko" method="POST" data-sending="{t("Sending", "Enviando")}" data-done="{t("Got it.", "Recibido.")}" data-next="{t("The Edinburg office has your note. For a faster answer call (956) 381-0055.", "La oficina de Edinburg ya tiene su mensaje. Para una respuesta más rápida, llame al (956) 381-0055.")}">'
            f'<input type="hidden" name="_subject" value="Alexandra\'s Plaza: suite inquiry from acunargv.com{t("", " (Spanish page)")}"><input type="hidden" name="page" value="{t("alexandras-plaza/last-suite", "es/alexandras-plaza/ultimo-local")}">'
            f'<label>{t("Your name", "Su nombre")}<input type="text" name="name" required autocomplete="name"></label><label>{t("Phone", "Teléfono")}<input type="tel" name="phone" required autocomplete="tel"></label><label>{t("Your business", "Su negocio")}<input type="text" name="business" autocomplete="organization"></label>'
            f'<label>{t("What would you run out of the suite?", "¿Qué pondría en el local?")}<textarea name="message" rows="3"></textarea></label><button type="submit" class="cta" data-cta="suite-form">{t("Ask about the suite", "Pregunte por el local")}</button>'
            f'<p class="consent">{t("Sending this shares the details typed above with the Edinburg office. Nothing is sold, and nothing is shared for advertising.", "Al enviar esto, comparte los datos de arriba con la oficina de Edinburg. No se vende nada ni se comparte para publicidad.")} <a href="/privacy">{t("Privacy", "Privacidad (en inglés)")}</a>.</p></form>')
    sec = ('<section class="pad two"><figure data-r>' + pic(Z + 'front-near', t('The front of Alexandra\'s Plaza, six storefronts and the new concrete lot, December 16, 2026', 'El frente de Alexandra\'s Plaza, seis locales y el estacionamiento nuevo de concreto, 16 de diciembre de 2026'), '(max-width:820px) 100vw, 55vw') + '<figcaption>' + t('December 16, 2026.', '16 de diciembre de 2026.') + '</figcaption></figure><div data-r style="--i:2"><h2>' + t('Your own front door on Montecristo.', 'Su propia puerta sobre Montecristo.') + '</h2><p>'
           + t('Six storefronts stand in one row, glass to the parking lot, under one long awning. Five were leased before the building was finished. This is the one that is left.', 'Son seis locales en fila, con ventanales hacia el estacionamiento, bajo un mismo tejado al frente. Cinco se rentaron antes de terminar el edificio. Este es el que queda.') + '</p><p>'
           + t('At about 550 square feet it is a size one owner can run, on one of the busiest corridors in Edinburg.', 'Con unos 550 pies cuadrados, es un tamaño que un solo dueño puede atender, en una de las avenidas con más tráfico de Edinburg.') + '</p></div></section>'
           '<section class="pad"><h2 data-r>' + t('Where the building stands.', 'Cómo va el edificio.') + '</h2>' + ul([(t('Done', 'Terminado'), t('Ground, frame, stucco and the concrete parking lot.', 'Terreno, estructura, estuco y el estacionamiento de concreto.')), (t('Now', 'Ahora'), t('Finishing touches.', 'Los últimos detalles.')), (t('Then', 'Después'), t('The doors open.', 'Se abren las puertas.'))], 'big') + '<div class="shots">'
           + shot(pic(Z + 'corner', t('Alexandra\'s Plaza from the corner, December 16, 2026', 'Alexandra\'s Plaza desde la esquina, 16 de diciembre de 2026'), '(max-width:820px) 100vw, 45vw'), t('From the corner.', 'Desde la esquina.'), True) + shot(pic(Z + 'front-high', t('Alexandra\'s Plaza and the new concrete lot from above, with W Montecristo behind it', 'Alexandra\'s Plaza y el estacionamiento desde arriba, con W Montecristo atrás'), '(max-width:820px) 100vw, 45vw'), t('From above, with W Montecristo behind it.', 'Desde arriba, con W Montecristo atrás.'), True, 1) + '</div></section>'
           '<section class="pad two"><div data-r><h2>' + t('A landlord you can look in the eye.', 'Un dueño al que puede ver a los ojos.') + '</h2><p>' + t('For twenty years, Robert Acuña pointed at an empty lot near the family\'s childhood home and talked about the plaza he would build. This is it. It carries his only daughter\'s name, and the family that built it is the family you lease from.', 'Durante veinte años, Robert Acuña señaló un lote vacío cerca de la casa donde creció la familia y habló de la plaza que iba a construir. Es esta. Lleva el nombre de su única hija, y la familia que la construyó es la misma que le renta.') + '</p><p>'
           + t('No application portal, and no waiting on a manager in another state.', 'Sin portales de solicitud y sin esperar a un gerente en otro estado.') + '</p></div><figure data-r style="--i:2">' + pic(Z + 'tower', t('The corner tower of Alexandra\'s Plaza, stucco and storefront glass finished', 'La torre de la esquina de Alexandra\'s Plaza, con estuco y ventanales terminados'), '(max-width:820px) 100vw, 40vw') + '</figure></section>'
           '<section class="pad last two even"><div data-r><h2>' + t('Ask about the suite.', 'Pregunte por el local.') + '</h2><p>' + t('Call and you are talking to the family, or leave your number and the Edinburg office gets it.', 'Llame y habla con la familia, o deje su número y le llega a la oficina de Edinburg.') + f'</p><p><a class="lk2" data-cta="suite-call" href="{TEL}">(956) 381-0055</a></p>'
           + dl([(t('Address', 'Dirección'), '1112 W Montecristo, Edinburg, Texas'), (t('Size', 'Tamaño'), t('About 550 sq ft', 'Unos 550 pies cuadrados')), (t('Left', 'Disponibles'), t('1 of 6 suites', '1 de 6 locales')), (t('Leased by', 'Renta'), t('The owner, direct', 'El dueño, trato directo')), (t('Status', 'Avance'), t('Finishing touches', 'Últimos detalles'))]).replace(' data-r', '') + f'</div>{form}</section>')
    ld = {'@type': 'WebPage', 'about': {'@id': SITE + '/alexandras-plaza#plaza'}, 'mainEntity': {'@type': 'Offer', 'businessFunction': 'http://purl.org/goodrelations/v1#LeaseOut', 'availability': 'https://schema.org/LimitedAvailability', 'itemOffered': {'@type': 'Place', 'name': "The last suite at Alexandra's Plaza, about 550 sq ft", 'containedInPlace': {'@id': SITE + '/alexandras-plaza#plaza'}, 'address': {'@type': 'PostalAddress', 'streetAddress': '1112 W Montecristo', 'addressLocality': 'Edinburg', 'addressRegion': 'TX', 'addressCountry': 'US'}}}}
    return dict(brand='plaza', path='/alexandras-plaza/last-suite', es='/es/alexandras-plaza/ultimo-local', crumb=t('The last suite', 'El último local'), tag='plaza-suite', og='/images/plaza/plaza-dec16-og.jpg', ld=ld,
                title=t("Commercial Suite for Lease in Edinburg TX, 550 Sq Ft | Alexandra's Plaza", "Local comercial en renta en Edinburg TX, 550 pies² | Alexandra's Plaza"),
                desc=t("One commercial suite left for lease at Alexandra's Plaza, 1112 W Montecristo, Edinburg, Texas. About 550 sq ft, leased direct from the owner. Call (956) 381-0055.", "Queda un local comercial en renta en Alexandra's Plaza, 1112 W Montecristo, Edinburg, Texas. Unos 550 pies cuadrados, trato directo con el dueño. Llame al (956) 381-0055."),
                body=('<div class="pic drift" aria-hidden="true">' + pic(Z + 'front', '', '(max-width:820px) 100vw, 74vw', eager=True) + '</div>', '<h1>' + t('One suite left on Montecristo.', 'Queda un local en Montecristo.') + '</h1><p>' + t('About 550 square feet for lease at Alexandra\'s Plaza in Edinburg, straight from the family that built it.', 'Unos 550 pies cuadrados en renta en Alexandra\'s Plaza, en Edinburg, directo con la familia que la construyó.') + f'</p>{ask}', glance), sections=sec)


def render(p, L):
    en, b = L == 'en', BRAND[p['brand']]
    enp = p['path']
    esp = p.get('es') or '/es' + enp
    me = enp if en else esp
    ld = dict({'@context': 'https://schema.org'}, **p['ld'])
    ld.update({'@id': SITE + me, 'url': SITE + me, 'name': p['title'], 'description': p['desc'], 'inLanguage': L, 'image': SITE + p['og']})
    crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': b['label'], 'item': SITE + b['home']}, {'@type': 'ListItem', 'position': 2, 'name': p['crumb'], 'item': SITE + me}]}
    foot = b['footer']
    if not en:
        for k, v in FOOT_ES.items():
            foot = foot.replace('>' + k + '</a>', '>' + v + '</a>')
    hero, say, glance = p['body']
    alt = f'<a class="lang" lang="{"es" if en else "en"}" hreflang="{"es" if en else "en"}" href="{esp if en else enp}">{"Español" if en else "English"}</a>'
    J = lambda d: json.dumps(d, ensure_ascii=False, indent=1)
    root = f':root{{color-scheme:dark;--bg:{b["bg"]};--ink:{b["ink"]};--soft:{b["soft"]};--dim:{b["dim"]};--gold:{b["gold"]};--line:{b["gold"]}3d;--grad:{b["grad"]};--head:{b["head"]};--hw:{b["hw"]};--mk:{b["mk"]};--wd:{b["wd"]};--g:max(4.4vw,20px,env(safe-area-inset-left,0px),env(safe-area-inset-right,0px))}}'
    extra = '\n.rates{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(28px,4vw,64px);margin-top:26px}.rates>div{display:flex;flex-direction:column}.rates .facts{grid-template-columns:minmax(0,1fr)}.rates .facts dt{padding-bottom:0}.rates .facts dd{border:0;padding-top:2px}.rates .go{margin-top:auto;padding-top:20px;flex-direction:column;align-items:flex-start}.rates .go:not(:has(.lk2)){padding-bottom:60px}@media(max-width:820px){.rates{grid-template-columns:minmax(0,1fr);gap:48px}.rates .go:not(:has(.lk2)){padding-bottom:0}}' if 'class="rates"' in p['sections'] else ''
    return f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="x-build" content="__BUILD_SHA__">
<title>{e(p["title"])}</title>
<link rel="canonical" href="{SITE}{me}">
<link rel="alternate" hreflang="en" href="{SITE}{enp}">
<link rel="alternate" hreflang="es" href="{SITE}{esp}">
<link rel="alternate" hreflang="x-default" href="{SITE}{enp}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="description" content="{e(p["desc"])}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(p["title"])}">
<meta property="og:description" content="{e(p["desc"])}">
<meta property="og:image" content="{SITE}{p["og"]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{SITE}{me}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{b["bg"]}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{b["fonts"].replace("&", "&amp;")}&amp;display=swap">
<script type="application/ld+json">
{J(ld)}
</script>
<script type="application/ld+json">
{J(crumbs)}
</script>
<style>
{root}
{CSS}{extra}
</style>
{b["gate"]}
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
{b["defs"]}
<a class="skip" href="#main">{"Skip to content" if en else "Saltar al contenido"}</a>
<main id="main">
<div class="hero">
{hero}
<nav><a class="home" href="{b["home"]}" aria-label="{e(b["label"])}"><span class="mk">{b["mark"]}</span><span class="wd">{b["word"]}</span></a>{alt}<a class="ph" data-cta="menu" href="{TEL}">(956) 381-0055</a></nav>
<div class="crumb"><ol><li><a href="{b["home"]}">{b["label"]}</a></li><li aria-current="page">{p["crumb"]}</li></ol></div>
<div class="say">{say}</div>
<ul class="glance">{"".join(f"<li><b>{x}</b><span>{y}</span></li>" for x, y in glance)}</ul>
</div>
{p["sections"]}
</main>
{foot}
<div class="note">&copy; 2026 The Acuña Organizations</div>
<script>
{JS.replace("TAG", p["tag"] + ("" if en else "-es"))}
</script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
''', me


def all_pages():
    for L in ('en', 'es'):
        for k in HOMES:
            yield home_page(k, L), L
        for k in ('stay', 'events', 'rates'):
            yield gwin_page(k, L), L
        yield suite_page(L), L


if __name__ == '__main__':
    for p, L in all_pages():
        text, me = render(p, L)
        out = me.lstrip('/') + '.html'
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print('wrote', out, len(text))
