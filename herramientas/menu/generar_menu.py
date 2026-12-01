import re
import base64, os, random
D = os.path.dirname(os.path.abspath(__file__))
def b64(n):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(D, 'img', n + '.jpg'), 'rb').read()).decode()

def torn(seed, steps=24, amp=1.6):
    r = random.Random(seed); pts = []
    for i in range(steps + 1): pts.append(f'{i*100/steps:.1f}% {r.uniform(0,amp):.1f}%')
    for i in range(steps + 1): pts.append(f'{100-r.uniform(0,amp):.1f}% {i*100/steps:.1f}%')
    for i in range(steps, -1, -1): pts.append(f'{i*100/steps:.1f}% {100-r.uniform(0,amp):.1f}%')
    for i in range(steps, -1, -1): pts.append(f'{r.uniform(0,amp):.1f}% {i*100/steps:.1f}%')
    return 'polygon(' + ','.join(pts) + ')'

SEED = [0]
def nxt():
    SEED[0] += 1; return SEED[0]

def ph(img, x, y, w, h, r, pos='center', cls=''):
    return (f'<div class="ph {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({r}deg);clip-path:{torn(nxt())}">'
            f'<img src="{b64(img)}" alt="" style="object-position:{pos}"><div class="dots"></div></div>'
            f'<span class="tape" style="left:{x+w*0.4:.0f}px;top:{y-16}px;transform:rotate({r-7}deg)"></span>')

def hl(t):
    words = t.split('<br>') if t == 'PARA<br>TOMAR' else [t]
    out = []
    for w in words:
        parts = w.split('<br>')
        done = False
        res = []
        for p in parts:
            if not done:
                m = re.search('[AÁ]', p)
                if m:
                    p = p[:m.start()] + '<span style="color:#E84218;-webkit-text-stroke:3px #1B1410;paint-order:stroke fill">' + m.group(0) + '</span>' + p[m.end():]
                    done = True
            res.append(p)
        out.append('<br>'.join(res))
    return '<br>'.join(out) if t == 'PARA<br>TOMAR' else out[0]

def title(t, x, y, size, r=0):
    t = hl(t)
    return f'<h1 style="left:{x}px;top:{y}px;font-size:{size}px;transform:rotate({r}deg)">{t}</h1>'

def tag(t, x, y, r=-4):
    return f'<p class="tag" style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{t}</p>'

def stk(p, r=-3):
    return f'<span class="stk" style="transform:rotate({r}deg)">{p}</span>'

def items(lst, compact=False):
    out = []
    for i, it in enumerate(lst):
        n, d, p = it
        rot = (-3, 3, -2, 4, -4)[i % 5]
        out.append(f'<div class="it{" c" if compact else ""}"><p class="nm">{n}</p><p class="ds">{d}</p>{stk(p, rot) if p else ""}</div>')
    return ''.join(out)

def paper(x, y, w, r, inner, cls=''):
    return (f'<div class="paper {cls}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);clip-path:{torn(nxt(), 16, 1.0)}">{inner}</div>')

def postit(x, y, w, r, head, text):
    return f'<div class="postit" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><p class="ph1">{head}</p><p class="pt">{text}</p></div>'

def kraft(x, y, w, r, head, text):
    return f'<div class="kraft" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><p class="kh">{head}</p><div class="kt">{text}</div></div>'

def stamp(t, x, y, r=-12):
    return f'<div class="stamp" style="left:{x}px;top:{y}px;transform:rotate({r}deg)"><span>{t}</span></div>'

def arrow(x, y, w, h, d, r=0):
    return (f'<svg class="arrow" style="left:{x}px;top:{y}px;transform:rotate({r}deg)" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<path d="{d}" fill="none" stroke="#E84218" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

WM = '<div class="wm">' + ''.join('<div class="wr' + (' off' if i % 2 else '') + '">' + '<span>ATRÉVETE</span>' * 12 + '</div>' for i in range(32)) + '</div>'

def page(n, body):
    return (f'<section class="slide"><div class="grain"></div>'
            f'{WM}'
            f'{body}<p class="foot">pide por whatsapp · gran concepción</p><p class="pg">{n}</p></section>')

P = []
# 01 Portada
P.append(page('01', ph('brisket2', 440, 60, 620, 720, 3, 'center 60%') +
    title('RÁ<br>JATE', 40, 40, 260, -3) +
    f'<p class="big-mark" style="left:40px;top:590px;transform:rotate(-5deg)">¿Con quién te vai a rajar?</p>' +
    paper(40, 760, 560, -1.5,
          '<p class="hd">Índice</p>' + ''.join(f'<p class="ix"><span>{a}</span><i></i><b>{b}</b></p>' for a, b in [
              ('Carnes ahumadas', '02'), ('Hamburguesas', '03'), ('Sándwiches', '04'), ('Pizzas', '05'),
              ('Papas', '06'), ('Aderezos y encurtidos', '07'), ('Combos y Caja Atrévete', '08'), ('Para tomar', '09')])) +
    kraft(650, 840, 390, 3, 'Cómo pedir',
          '<p>1. Mira la carta y elige.</p><p>2. Elige tu aderezo: el primero va por la casa.</p><p>3. Escríbenos por WhatsApp. Si no sabes qué pedir, cuéntanos cuántos son y te lo armamos.</p>') +
    stamp('carne<br>nacional', 880, 700)))

# 02 Carnes
P.append(page('02', ph('c_sand1', 470, 320, 660, 720, 3, 'center 60%') +
    title('CAR<br>NES', 40, 30, 200, -3) + tag('ahumadas en la casa', 430, 110, 4) +
    paper(40, 420, 460, -2, items([
        ('Brisket Rájate', 'pecho de res en láminas · 250 g · medio kilo a $25.990', '$13.990'),
        ('Pollo Rájate', 'asado y ahumado · mantequilla, limón y miel · medio a $10.990', '$19.990'),
        ('Costillas BBQ', 'whisky y cerveza negra, o miel y merkén · entera a $29.990', '$16.990'),
        ('Alitas ahumadas', 'tutitos y alitas con baño de humo · 20 u a $17.990', '$9.990'),
        ('Alitas fritas', 'cocidas y fritas, sin humo · 20 u a $17.990', '$9.990')], True)) +
    postit(560, 180, 420, 4, 'Sugerencia del chef',
           'Brisket con cebolla morada encurtida y salsa de durazno chipotle. El ácido corta la grasa y la fruta acompaña el humo.') +
    kraft(560, 1080, 470, -2, 'Tiempos de humo (aprox.)',
          '<p>Brisket 12 a 14 h · Pulled pork 10 a 12 h</p><p>Costillas 5 a 6 h · Pollo 2 h · Alitas 1,5 h</p><p class="sm">En ahumador a pellets. Por eso hay lotes: cuando se acaba, se acaba.</p>')))

# 03 Hamburguesas
P.append(page('03', ph('c_burger', -40, 60, 640, 720, -3, '25% 35%') +
    title('HAMBUR<br>GUESAS', 570, 50, 138, 3) + tag('smash en brioche', 60, 800, -5) +
    paper(520, 400, 500, 2, items([
        ('La Rájate', 'doble smash · cheddar · lechuga · tomate · cebolla morada · pepinillo · Rájate Sauce', '$8.990'),
        ('La Humo', 'doble smash · cheddar · brisket picado · mermelada de tocino con whisky · cebolla encurtida y crispy', '$10.490'),
        ('La Fuego', 'doble smash · cheddar · miel y merkén · ajo asado · pimentón asado · jalapeño · ranch ahumado', '$9.490')])) +
    kraft(40, 880, 440, -2, '¿Por qué smash?',
          '<p>La carne se aplasta contra la plancha bien caliente. Más costra dorada, más sabor en cada mordida.</p>') +
    postit(540, 1040, 470, 3, 'Sugerencia del chef',
           'La Humo con cebolla encurtida extra: la mermelada de tocino es dulce y el encurtido la equilibra.') +
    arrow(470, 820, 120, 120, 'M10 10 C 60 20, 90 60, 100 105 M80 92 L100 108 L108 84', 10)))

# 04 Sándwiches
P.append(page('04', ph('sandwich', -60, 640, 680, 520, 2, 'center 76%') +
    title('SÁND<br>WICHES', 40, 30, 170, -3) + tag('en ciabatta', 60, 1170, -4) +
    paper(560, 330, 480, -2, items([
        ('El Ahumado', 'brisket en láminas · mantecoso fundido · pepinillo · cebolla encurtida · rúcula · Rájate Sauce', '$10.990'),
        ('El Desmechado', 'pulled pork ahumado · coleslaw morado · pepinillo · BBQ de la casa', '$9.490'),
        ('El Crujiente', 'pollo apanado crujiente · lechuga · pepinillo · coleslaw morado · ranch ahumado', '$8.490')])) +
    postit(60, 380, 430, -3, 'Sugerencia del chef',
           'El Ahumado con un pote de durazno chipotle: la fruta y el chipotle levantan el humo del brisket.') +
    kraft(580, 1040, 450, 2, '¿Por qué ciabatta?',
          '<p>Miga abierta y corteza firme: aguanta los jugos de la carne sin desarmarse.</p>')))

# 05 Pizzas
P.append(page('05', ph('pizza2', 470, 40, 620, 860, 3, 'center 55%', 'vivid') +
    title('PIZ<br>ZAS', 40, 930, 170, -3) + tag('15 cm · horno de piedra', 600, 930, 4) +
    paper(40, 60, 470, -2, '<p class="hd">Arma tu trío</p><p class="sub">elige 3 de 4 sabores</p>' + items([
        ('Pepperoni', 'tomate · mozzarella · pepperoni', ''),
        ('La Ahumada', 'brisket · cebolla caramelizada · mantecoso · Rájate Sauce', ''),
        ('La Verde', 'pimentón de 3 colores · champiñón · tomate deshidratado · rúcula', ''),
        ('Hawaiana Rájate', 'pulled pork · piña a la parrilla · ajo asado · cebolla encurtida', '')], True) +
        '<div class="trio">el trío ' + stk('$9.990', -4) + '</div>') +
    postit(560, 1060, 450, 3, 'Sugerencia del chef',
           'Una de carne, una clásica y La Verde: la verde limpia el paladar entre las otras dos.')))

# 06 Papas
P.append(page('06', ph('papas', 520, 50, 560, 560, -2, 'center', 'vivid') +
    title('PA<br>PAS', 40, 30, 230, -3) +
    paper(40, 520, 560, 1.5, items([
        ('Papas fritas', 'de la casa · familiar a $6.990', '$3.990'),
        ('Las Chillanejas', 'encebollado · brisket picado · longaniza de Chillán · para compartir', '$14.990'),
        ('Chorrillana Rájate', 'brisket · pulled pork · encebollado · huevo frito · para dos', '$16.990'),
        ('Las Revueltas', 'salsa de queso · porotos negros · choclo · pimentón de 3 colores · cebollín', '$10.990'),
        ('Las Cochinas', 'salsa cheddar · tocino crocante · cebolla crispy · cebollín', '$9.990')], True)) +
    kraft(650, 680, 380, 3, '¿Por qué Chillanejas?',
          '<p>Llevan longaniza de Chillán. De ahí viene Rájate.</p>') +
    postit(650, 920, 380, -3, 'Sugerencia del chef',
           'Papas fritas solas con dos aderezos para mojar: salsa cheddar y mayo nacho.')))

# 07 Aderezos y encurtidos
sw = [('Lactonesa', '#F3EEE2'), ('De ajo', '#EFE2C4'), ('Ajo cilantro', '#6FA24A'), ('Ranch ahumado', '#E9DCC6'),
      ('Cevichada', '#E8C23A'), ('Mayo nacho', '#E58A2E'), ('Salsa cheddar', '#E8B53A'), ('Rájate Sauce', '#3D1F14'),
      ('Cereza, ajo y jengibre', '#7A1F2B'), ('Durazno chipotle', '#D9932E'), ('Piña sriracha', '#E07A2A')]
P.append(page('07', ph('alitas', 620, 640, 480, 720, 3, 'center 45%') +
    title('ADE<br>REZOS', 40, 30, 190, -3) + tag('el primero va por la casa · extra $700', 40, 380, -2) +
    '<div class="swatches">' + ''.join(f'<div class="sw"><i style="background:{c}"></i><span>{n}</span></div>' for n, c in sw) + '</div>' +
    kraft(600, 70, 440, 3, 'Cómo usarlas',
          '<p>Alitas fritas → cevichada</p><p>Brisket → durazno chipotle</p><p>Costillas → cereza, ajo y jengibre</p><p>Pollo → ajo cilantro</p><p>Papas → cheddar o mayo nacho</p><p>La Fuego → ranch ahumado: calma el picante</p>') +
    paper(40, 850, 540, -2, '<p class="hd">Encurtidos de la casa</p><p class="sub">porción extra $800</p>' + items([
        ('Cebolla morada encurtida', 'ácida y crujiente', ''), ('Pepinillos', 'los clásicos', ''), ('Jalapeño encurtido', 'pica y refresca', '')], True) +
        '<p class="why">¿Por qué? El ácido corta la grasa y limpia el paladar entre mordida y mordida.</p>')))

# 08 Combos y Caja
combos = [('Pa’ mí', 'La Rájate, papas y lata', 12990, 1), ('Pa’ dos', '2 hamburguesas, papas familiares y 2 latas', 24990, 2),
          ('La familia', 'pollo, trío de pizzas, papas familiares y 1,5 L', 34990, 4),
          ('Los que se rajan', 'medio kilo de brisket, pollo, papas familiares, 1,5 L y 2 salsas', 49990, 4),
          ('La junta', 'brisket, pollo, costilla, 20 alitas, 2 tríos y 2 papas familiares', 109990, 8)]
f = lambda v: '$' + f'{round(v):,}'.replace(',', '.')
ticket = '<p class="hd">Combos</p><p class="sub">con picante o sin picante</p>' + ''.join(
    f'<div class="tk"><p class="nm">{n}</p><p class="ds">{d} · total {f(t)}</p><p class="pp">{f(t/k)} <small>{"por persona" if k>1 else "tu almuerzo"}</small></p></div>' for n, d, t, k in combos)
P.append(page('08', title('COM<br>BOS', 40, 30, 200, -3) +
    paper(480, 50, 560, 2, ticket, 'ticket') +
    ph('mini', 40, 420, 400, 300, -3, 'center') +
    kraft(40, 800, 420, -2, 'Caja Atrévete',
          '<p>Todo Rájate en mini, para probarlo todo.</p><p><b>$3.000</b> 1 mini burger y 1 salsa</p><p><b>$5.000</b> mini burger, mini sándwich, mini papas y 2 salsas</p><p><b>$10.000</b> 2 mini burgers, 2 mini sándwiches, alita ahumada y frita, mini papas y las 3 salsas de fruta</p>') +
    postit(500, 1100, 520, 3, '¿No sabes qué pedir?', 'Escríbenos cuántos son y te lo armamos.')))

# 09 Para tomar
P.append(page('09', ph('c_drink1', -40, 40, 620, 900, -2, 'center 70%') +
    title('PARA<br>TOMAR', 600, 60, 160, 4) +
    paper(560, 420, 480, -2, items([
        ('Limonada Rájate', '500 ml · de la casa', '$2.990'), ('Soda FIRE', '350 ml · artesanal', '$2.990'),
        ('Bebida en lata', '350 ml', '$1.500'), ('Bebida 1,5 L', 'para compartir', '$3.000')], True)) +
    postit(560, 960, 470, 3, 'Sugerencia del chef',
           'Limonada Rájate con brisket o costillas: el limón corta la grasa, igual que un encurtido.') +
    stamp('frías<br>siempre', 120, 1010)))

NOISE = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='.55'/%3E%3C/svg%3E\")"
CSS = '''body{margin:0;background:#0b0908}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background:#FFCC00;color:#1B1410;margin:0 auto 40px;font-family:'Space Mono',monospace}
.grain{position:absolute;inset:0;background:NOISE;mix-blend-mode:multiply;opacity:.25}
.wm{position:absolute;left:-600px;top:-600px;width:2400px;height:2600px;transform:rotate(-30deg);transform-origin:center;overflow:hidden}
.wr{height:80px;line-height:80px;white-space:nowrap;font-family:Anton,Impact,sans-serif;font-size:54px;letter-spacing:4px;color:#E8B400}
.wr.off{margin-left:-130px}
.wr span{display:inline-block;width:260px;text-align:left}
.ph{position:absolute;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.6)}
.ph img{width:100%;height:100%;object-fit:cover;filter:contrast(1.15) saturate(1.15)}
.ph.vivid img{filter:saturate(1.4) brightness(1.15) contrast(1.08)}
.ph.xerox img{filter:grayscale(1) contrast(1.6) brightness(.9)}
.ph.xerox::after{content:"";position:absolute;inset:0;background:#F26A1F;mix-blend-mode:multiply;opacity:.75}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(0,0,0,.35) 1px,transparent 1.6px);background-size:6px 6px;mix-blend-mode:multiply;opacity:.5;z-index:1}
.tape{position:absolute;width:180px;height:42px;background:rgba(232,222,196,.55);box-shadow:0 2px 4px rgba(0,0,0,.25)}
h1{position:absolute;margin:0;font-family:Anton,Impact,sans-serif;font-weight:400;line-height:.86;color:#1B1410;letter-spacing:1px;text-shadow:4px 0 #FFCC00,-4px 0 #FFCC00,0 4px #FFCC00,0 -4px #FFCC00,3px 3px #FFCC00,-3px 3px #FFCC00,3px -3px #FFCC00,-3px -3px #FFCC00}
.tag{position:absolute;margin:0;background:#E84218;color:#fff;box-shadow:0 6px 12px rgba(27,20,16,.45);font-family:'Permanent Marker',cursive;font-size:30px;padding:6px 16px;white-space:nowrap}
.big-mark{position:absolute;margin:0;font-family:'Permanent Marker',cursive;font-size:58px;color:#1B1410;white-space:nowrap;background:#FFCC00;padding:2px 14px;box-shadow:0 0 0 6px #FFCC00;text-shadow:4px 0 #FFCC00,-4px 0 #FFCC00,0 4px #FFCC00,0 -4px #FFCC00,3px 3px #FFCC00,-3px 3px #FFCC00,3px -3px #FFCC00,-3px -3px #FFCC00}
.paper{position:absolute;background:#EFE6D2;color:#1d1714;padding:36px 36px 26px;box-shadow:0 14px 30px rgba(0,0,0,.55)}
.paper.ticket{background:#F4F0E6;font-size:15px}
.hd{margin:0;font-family:Anton,Impact,sans-serif;font-size:50px;line-height:1;text-transform:uppercase}
.sub{margin:6px 0 10px;font-size:17px;color:#6b5d52}
.it{position:relative;padding:16px 118px 16px 0;border-bottom:2px dashed rgba(29,23,20,.32)}
.it:last-child{border-bottom:0}
.nm{margin:0;font-family:Anton,Impact,sans-serif;font-size:42px;line-height:1;text-transform:uppercase}
.ds{margin:6px 0 0;font-size:16px;line-height:1.45}
.it.c{padding:11px 112px 11px 0}.it.c .nm{font-size:34px}.it.c .ds{font-size:15px}
.stk{position:absolute;right:-4px;top:14px;background:#E84218;color:#fff;font-family:'Permanent Marker',cursive;font-size:27px;padding:7px 11px;border-radius:6px;box-shadow:0 5px 10px rgba(27,20,16,.5);white-space:nowrap}
.trio{position:relative;margin-top:14px;font-family:'Permanent Marker',cursive;font-size:30px;height:54px}
.trio .stk{position:relative;display:inline-block;top:0;margin-left:8px}
.ix{display:flex;align-items:baseline;gap:8px;margin:12px 0 0;font-size:21px}
.ix i{flex:1;border-bottom:2px dotted rgba(29,23,20,.45)}
.ix b{font-family:Anton,Impact,sans-serif;font-weight:400;font-size:26px;color:#F26A1F}
.postit{position:absolute;background:#F4EBDD;color:#2a1610;padding:22px 24px;box-shadow:0 10px 20px rgba(0,0,0,.45)}
.ph1{margin:0 0 8px;font-family:'Permanent Marker',cursive;font-size:30px;color:#C2410C}
.pt{margin:0;font-size:18px;line-height:1.45}
.kraft{position:absolute;background:#1B1410;color:#F4EBDD;padding:22px 26px;box-shadow:0 10px 20px rgba(0,0,0,.45)}
.kh{margin:0 0 10px;font-family:Anton,Impact,sans-serif;font-size:32px;line-height:1;text-transform:uppercase;color:#FFCC00}
.kt p{margin:0 0 7px;font-size:17px;line-height:1.4}.kt .sm{font-size:15px;opacity:.85}
.why{margin:12px 0 0;font-size:16px;line-height:1.4;color:#4a3b31}
.stamp{position:absolute;width:150px;height:150px;border:5px solid #E84218;border-radius:50%;background:#FFCC00;display:grid;place-items:center;text-align:center;color:#E84218;font-family:'Permanent Marker',cursive;font-size:24px;line-height:1.05;opacity:1}
.arrow{position:absolute;overflow:visible}
.swatches{position:absolute;left:40px;top:450px;width:560px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px 8px}
.sw{display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center}
.sw i{width:64px;height:64px;border-radius:50%;border:4px solid #F4EBDD;box-shadow:0 4px 10px rgba(0,0,0,.5)}
.sw span{font-family:'Permanent Marker',cursive;font-size:19px;line-height:1.1;color:#1B1410}
.tk{padding:12px 0;border-bottom:2px dashed rgba(29,23,20,.3)}
.tk .nm{font-size:32px}.tk .ds{font-size:14px}
.pp{margin:6px 0 0;font-family:'Permanent Marker',cursive;font-size:30px;color:#F26A1F}.pp small{font-family:'Space Mono',monospace;font-size:14px;color:#4a3b31}
.foot{position:absolute;left:44px;bottom:30px;margin:0;font-size:16px;letter-spacing:2px;text-transform:uppercase;color:#3B2A20}
.pg{position:absolute;right:44px;bottom:22px;margin:0;font-family:Anton,Impact,sans-serif;font-size:40px;color:#1B1410;background:#FFCC00;padding:0 10px;box-shadow:0 0 0 4px #FFCC00}'''.replace('NOISE', NOISE)
html = ('<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Menú Rájate</title>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Permanent+Marker&family=Space+Mono:wght@400;700&display=swap">'
        f'<style>{CSS}</style></head><body>' + '\n'.join(P) + '</body></html>')
open(os.path.join(D, 'bg_canario.html'), 'w', encoding='utf-8').write(html)
print('ok', len(P))
