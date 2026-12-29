#!/usr/bin/env python3
"""Generates the seven language pages. Edit the texts here, then run: python3 build.py

Set LIVE to True once Apple has approved the bundle: the button then opens the App Store.
"""
from html import escape as e
from pathlib import Path

LIVE = False
BUNDLE = "https://apps.apple.com/app-bundle/id6853553360"
SITE = "https://xerxex52.github.io/Maker-Workshop-Bundle/"
APPS = {"circuit": ("Circuit Detective", "id6813993713", "circuit-detective"),
        "cpu": ("CPU Decoded", "id6821012004", "cpu-decoded"),
        "gears": ("Rouages", "id6821554480", "rouages")}
LANGS = {"fr": ("", "Français"), "en": ("en/", "English"), "es": ("es/", "Español"), "de": ("de/", "Deutsch"),
         "pt-PT": ("pt-PT/", "Português"), "ja": ("ja/", "日本語"), "zh-Hant": ("zh-Hant/", "繁體中文")}

T = {
"fr": dict(name="Pack Atelier Maker", h1="Trois ateliers pour comprendre comment ça marche.",
  lead="Réparez un circuit, construisez un processeur, mettez une machine en mouvement. Trois apps pour iPhone et iPad, réunies dans un seul lot.",
  soon="Bientôt sur l’App Store", buy="Voir le lot sur l’App Store",
  own="Le lot coûte moins cher que les trois apps séparées. Si vous en avez déjà une, l’App Store déduit ce que vous avez payé.",
  circuit=("Trouvez la panne, réparez le circuit.", ["77 missions, des résistances aux transistors", "Multimètre et oscilloscope à manipuler", "Plaque d’essai pour vos montages"], "L’atelier de Circuit Detective, avec un multimètre et une carte électronique"),
  cpu=("Des portes logiques jusqu’au processeur 4 bits que vous programmez.", ["72 missions, du premier bit à l’assembleur", "Analyseur logique et tables de vérité", "Atelier libre pour vos propres circuits"], "Un processeur 4 bits relié à sa mémoire dans CPU Decoded"),
  gears=("Tournez la manivelle et regardez la force changer.", ["62 missions : engrenages, courroies, moteurs", "Jusqu’au treuil et à l’axe d’imprimante 3D", "Un banc d’essai et ses 20 défis"], "Un train d’engrenages sur le banc d’essai de Rouages"),
  see="{} sur l’App Store", common="On apprend en manipulant.",
  body=["Chaque app part de zéro et avance pas à pas. Vous touchez, vous mesurez, vous essayez, et l’app explique ce qui vient de se passer.", "Tout fonctionne hors ligne, sans compte, sans publicité et sans abonnement."], langs="",
  support="Aide {}", all="Toutes les apps Simorgh", pick="Langues"),
"en": dict(name="Maker Workshop Bundle", h1="Three workshops to see how things work.",
  lead="Repair a circuit, build a processor, set a machine in motion. Three apps for iPhone and iPad, together in one bundle.",
  soon="Coming soon to the App Store", buy="View the bundle on the App Store",
  own="The bundle costs less than the three apps bought separately. If you already own one, the App Store deducts what you paid.",
  circuit=("Find the fault, repair the circuit.", ["77 missions, from resistors to transistors", "A multimeter and an oscilloscope to handle", "A breadboard for your own builds"], "The Circuit Detective workshop, with a multimeter and a circuit board"),
  cpu=("From logic gates to a 4-bit processor you program yourself.", ["72 missions, from the first bit to assembly", "Logic analyzer and truth tables", "An open workshop for your own circuits"], "A 4-bit processor wired to its memory in CPU Decoded"),
  gears=("Turn the crank and watch the force change.", ["62 missions: gears, belts and motors", "Up to a winch and a 3D printer axis", "A test bench with 20 challenges"], "A gear train on the Rouages test bench"),
  see="{} on the App Store", common="You learn by handling things.",
  body=["Each app starts from zero and moves one step at a time. You touch, measure and try, and the app explains what just happened.", "Everything works offline, with no account, no ads and no subscription."], langs="",
  support="{} support", all="All Simorgh apps", pick="Languages"),
"es": dict(name="Pack Taller Maker", h1="Tres talleres para entender cómo funcionan las cosas.",
  lead="Repara un circuito, construye un procesador, pon una máquina en movimiento. Tres apps para iPhone y iPad, reunidas en un solo paquete.",
  soon="Muy pronto en el App Store", buy="Ver el paquete en el App Store",
  own="El paquete cuesta menos que las tres apps por separado. Si ya tienes una, el App Store descuenta lo que pagaste.",
  circuit=("Encuentra la avería y repara el circuito.", ["77 misiones, de las resistencias a los transistores", "Multímetro y osciloscopio para practicar", "Placa de pruebas para tus montajes"], "El taller de Circuit Detective, con un multímetro y una placa electrónica"),
  cpu=("De las puertas lógicas a un procesador de 4 bits que programas tú.", ["72 misiones, del primer bit al ensamblador", "Analizador lógico y tablas de verdad", "Taller libre para tus propios circuitos"], "Un procesador de 4 bits conectado a su memoria en CPU Decoded"),
  gears=("Gira la manivela y mira cómo cambia la fuerza.", ["62 misiones: engranajes, correas y motores", "Hasta un cabrestante y un eje de impresora 3D", "Un banco de pruebas con 20 retos"], "Un tren de engranajes en el banco de pruebas de Rouages"),
  see="{} en el App Store", common="Se aprende con las manos.",
  body=["Cada app empieza desde cero y avanza paso a paso. Tocas, mides, pruebas, y la app explica lo que acaba de pasar.", "Todo funciona sin conexión, sin cuenta, sin publicidad y sin suscripción."], langs="",
  support="Ayuda de {}", all="Todas las apps de Simorgh", pick="Idiomas"),
"de": dict(name="Maker-Werkstatt-Paket", h1="Drei Werkstätten, die zeigen, wie Dinge funktionieren.",
  lead="Repariere eine Schaltung, baue einen Prozessor, setze eine Maschine in Bewegung. Drei Apps für iPhone und iPad in einem Paket.",
  soon="Bald im App Store", buy="Paket im App Store ansehen",
  own="Das Paket kostet weniger als die drei Apps einzeln. Hast du schon eine davon, zieht der App Store den bezahlten Betrag ab.",
  circuit=("Finde den Fehler, repariere die Schaltung.", ["77 Missionen, vom Widerstand bis zum Transistor", "Multimeter und Oszilloskop zum Ausprobieren", "Steckbrett für eigene Aufbauten"], "Die Werkstatt von Circuit Detective mit Multimeter und Platine"),
  cpu=("Von Logikgattern bis zum 4-Bit-Prozessor, den du programmierst.", ["72 Missionen, vom ersten Bit bis Assembler", "Logikanalysator und Wahrheitstabellen", "Freie Werkstatt für eigene Schaltungen"], "Ein 4-Bit-Prozessor mit seinem Speicher in CPU Decoded"),
  gears=("Dreh die Kurbel und sieh, wie sich die Kraft ändert.", ["62 Missionen: Zahnräder, Riemen, Motoren", "Bis zur Seilwinde und zur 3D-Drucker-Achse", "Ein Prüfstand mit 20 Aufgaben"], "Ein Zahnradgetriebe auf dem Prüfstand von Rouages"),
  see="{} im App Store", common="Man lernt beim Ausprobieren.",
  body=["Jede App beginnt bei null und geht Schritt für Schritt voran. Du berührst, misst und probierst, und die App erklärt, was gerade passiert ist.", "Alles funktioniert offline, ohne Konto, ohne Werbung und ohne Abo."], langs="",
  support="Hilfe zu {}", all="Alle Simorgh-Apps", pick="Sprachen"),
"pt-PT": dict(name="Pacote Oficina Maker", h1="Três oficinas para perceber como as coisas funcionam.",
  lead="Repare um circuito, construa um processador, ponha uma máquina em movimento. Três apps para iPhone e iPad, reunidas num só pacote.",
  soon="Brevemente na App Store", buy="Ver o pacote na App Store",
  own="O pacote custa menos do que as três apps em separado. Se já tem uma, a App Store desconta o que pagou.",
  circuit=("Encontre a avaria e repare o circuito.", ["77 missões, das resistências aos transístores", "Multímetro e osciloscópio para praticar", "Placa de ensaio para as suas montagens"], "A oficina da Circuit Detective, com um multímetro e uma placa eletrónica"),
  cpu=("Das portas lógicas a um processador de 4 bits programado por si.", ["72 missões, do primeiro bit ao assembly", "Analisador lógico e tabelas de verdade", "Oficina livre para os seus circuitos"], "Um processador de 4 bits ligado à sua memória na CPU Decoded"),
  gears=("Rode a manivela e veja a força mudar.", ["62 missões: engrenagens, correias e motores", "Até ao guincho e ao eixo de uma impressora 3D", "Uma bancada de ensaio com 20 desafios"], "Um trem de engrenagens na bancada da Rouages"),
  see="{} na App Store", common="Aprende-se a experimentar.",
  body=["Cada app começa do zero e avança passo a passo. Toca, mede, experimenta, e a app explica o que acabou de acontecer.", "Tudo funciona sem ligação à internet, sem conta, sem publicidade e sem subscrição."],
  langs="A Circuit Detective está disponível em português. A CPU Decoded e a Rouages estão disponíveis em inglês, francês, espanhol e alemão.",
  support="Ajuda da {}", all="Todas as apps Simorgh", pick="Idiomas"),
"ja": dict(name="メイカー工房バンドル", h1="ものの仕組みがわかる、3つの工房。",
  lead="回路を修理し、プロセッサを組み立て、機械を動かす。iPhoneとiPad用の3つのアプリを、ひとつのバンドルにまとめました。",
  soon="App Storeで近日公開", buy="App Storeでバンドルを見る",
  own="3つのアプリを個別に購入するよりお得です。すでにお持ちのアプリがある場合は、支払い済みの金額がApp Storeで差し引かれます。",
  circuit=("故障を見つけて、回路を修理。", ["抵抗からトランジスタまで77のミッション", "マルチメータとオシロスコープを操作", "自由に組めるブレッドボード"], "マルチメータと基板が置かれたCircuit Detectiveの工房"),
  cpu=("論理ゲートから、自分でプログラムする4ビットプロセッサまで。", ["最初の1ビットからアセンブリまで72のミッション", "ロジックアナライザと真理値表", "自分の回路を作れる工房"], "メモリとつながったCPU Decodedの4ビットプロセッサ"),
  gears=("クランクを回して、力の変化を見てみよう。", ["歯車、ベルト、モーターを学ぶ62のミッション", "ウインチや3Dプリンターの軸まで", "20の課題がある実験台"], "Rouagesの実験台に並ぶ歯車"),
  see="App Storeで{}を見る", common="手を動かして学ぶ。",
  body=["どのアプリもゼロから始まり、一歩ずつ進みます。触れて、測って、試すと、何が起きたのかをアプリが説明します。", "すべてオフラインで使えます。アカウント登録、広告、サブスクリプションはありません。"],
  langs="Circuit Detectiveは日本語に対応しています。CPU DecodedとRouagesは英語、フランス語、スペイン語、ドイツ語で利用できます。",
  support="{}のサポート", all="Simorghのすべてのアプリ", pick="言語"),
"zh-Hant": dict(name="創客工作室套裝", h1="三個工作室，看懂事物如何運作。",
  lead="修理電路、打造處理器、讓機器動起來。三款 iPhone 與 iPad App，集合在一個套裝裡。",
  soon="即將在 App Store 推出", buy="在 App Store 查看套裝",
  own="套裝價格比分別購買三款 App 更優惠。如果你已經擁有其中一款，App Store 會扣除你已支付的金額。",
  circuit=("找出故障，修好電路。", ["77 個任務，從電阻到電晶體", "親手操作萬用電表和示波器", "可自由搭建的麵包板"], "Circuit Detective 的工作室，有萬用電表和電路板"),
  cpu=("從邏輯閘到由你編寫程式的 4 位元處理器。", ["72 個任務，從第一個位元到組合語言", "邏輯分析儀與真值表", "打造自己電路的自由工作室"], "CPU Decoded 中連接記憶體的 4 位元處理器"),
  gears=("轉動曲柄，看看力量如何變化。", ["62 個任務：齒輪、皮帶與馬達", "直到絞盤和 3D 列印機的軸", "有 20 項挑戰的測試台"], "Rouages 測試台上的齒輪組"),
  see="在 App Store 查看 {}", common="動手做，就能學會。",
  body=["每款 App 都從零開始，一步一步前進。你觸碰、測量、嘗試，App 會說明剛剛發生了什麼。", "全部可離線使用，無需帳號，沒有廣告，也沒有訂閱。"],
  langs="Circuit Detective 支援繁體中文。CPU Decoded 與 Rouages 提供英文、法文、西班牙文和德文版本。",
  support="{} 支援", all="所有 Simorgh App", pick="語言"),
}

def page(lang):
    t, (folder, _) = T[lang], LANGS[lang]
    up = "../" if folder else ""
    cpu = lang if lang in ("fr", "en", "es", "de") else "en"
    gears = "fr" if lang == "fr" else "en"
    here = ' aria-current="page"'
    langs = "".join(f'<a href="{(up + f) or "./"}" lang="{l}" hreflang="{l}"{here if l == lang else ""}>{n}</a>' for l, (f, n) in LANGS.items())
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{f}">' for l, (f, _) in LANGS.items())
    button = f'<a class="buy" href="{BUNDLE}">{e(t["buy"])}</a>' if LIVE else f'<span class="buy soon">{e(t["soon"])}</span>'
    def bench(key, image):
        name, ident, slug = APPS[key]
        line, facts, alt = t[key]
        return (f'<section class="bench {key}"><div class="wrap"><figure class="shot">{image.format(alt=e(alt))}</figure><div>'
                f'<h2>{name}</h2><p>{e(line)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in facts)}</ul>'
                f'<a class="more" href="https://apps.apple.com/app/{slug}/{ident}">{e(t["see"].format(name))}</a></div></div></section>')
    wide = lambda stem, extra="": (f'<img src="{up}assets/{stem}-900.webp" srcset="{up}assets/{stem}-900.webp 900w, {up}assets/{stem}-1600.webp 1600w" '
                         f'sizes="(max-width:820px) 100vw, 640px" width="1600" height="1200" alt="{{alt}}"{extra}>')
    body = [f"<p>{e(x)}</p>" for x in t["body"]] + ([f'<p>{e(t["langs"])}</p>'] if t["langs"] else [])
    help_links = "".join(f'<li><a href="https://xerxex52.github.io/{r}/support.html">{e(t["support"].format(n))}</a></li>' for r, n in
                         (("Circuit-Detective", "Circuit Detective"), ("CPU-Decoded", "CPU Decoded"), ("Rouage-site", "Rouages")))
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["name"])} · Circuit Detective, CPU Decoded, Rouages</title>
<meta name="description" content="{e(t["lead"])}"><meta name="theme-color" content="#14181c">
<meta property="og:title" content="{e(t["name"])}"><meta property="og:description" content="{e(t["lead"])}"><meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{folder}"><meta property="og:image" content="{SITE}assets/circuit-{lang}-1600.webp">
<link rel="canonical" href="{SITE}{folder}">{alternates}
<link rel="icon" href="{up}assets/icon-circuit.webp"><link rel="stylesheet" href="{up}style.css?v=2"></head>
<body>
<header class="wrap"><strong>{e(t["name"])}</strong><nav class="langs" aria-label="{e(t["pick"])}">{langs}</nav></header>
<main>
<section class="hero wrap"><h1>{e(t["h1"])}</h1><p class="lead">{e(t["lead"])}</p>
<div class="offer"><div class="icons"><img src="{up}assets/icon-circuit.webp" width="256" height="256" alt="Circuit Detective"><img src="{up}assets/icon-cpu-decoded.webp" width="256" height="256" alt="CPU Decoded"><img src="{up}assets/icon-rouages.jpg" width="256" height="256" alt="Rouages"></div>{button}
<p class="own">{e(t["own"])}</p></div></section>
{bench("circuit", wide(f"circuit-{lang}"))}
{bench("cpu", wide(f"cpu-{cpu}", ' loading="lazy"'))}
{bench("gears", f'<img src="{up}assets/gears-{gears}.jpg" width="644" height="1400" alt="{{alt}}" loading="lazy">')}
<section class="common wrap"><h2>{e(t["common"])}</h2>{"".join(body)}</section>
</main>
<footer><div class="wrap"><ul>{help_links}<li><a href="https://xerxex52.github.io/Simorgh-apps/">{e(t["all"])}</a></li></ul></div></footer>
</body></html>
'''

root = Path(__file__).parent
for lang, (folder, _) in LANGS.items():
    (root / folder).mkdir(exist_ok=True)
    (root / folder / "index.html").write_text(page(lang), encoding="utf-8")
print("7 pages")
