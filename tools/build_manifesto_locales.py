"""Render existing translations for crawlers; never rewrite manifesto-data.json."""
import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://stopthisplanet.com'
TEXT = {
    'en': ('The complete manifesto. Free to read.', 'Home', 'Support'),
    'ru': ('Полный манифест. Читать бесплатно.', 'Главная', 'Поддержка'),
    'es': ('El manifiesto completo. Lectura gratuita.', 'Inicio', 'Ayuda'),
    'pt': ('O manifesto completo. Leitura gratuita.', 'Início', 'Apoio'),
    'fr': ('Le manifeste complet. Lecture gratuite.', 'Accueil', 'Assistance'),
    'de': ('Das vollständige Manifest. Kostenlos lesen.', 'Startseite', 'Kontakt'),
    'zh': ('完整宣言，免费阅读。', '首页', '支持'),
    'ar': ('البيان الكامل. اقرأه مجانًا.', 'الرئيسية', 'الدعم'),
    'hi': ('पूरा घोषणापत्र। मुफ़्त पढ़ें।', 'मुखपृष्ठ', 'सहायता'),
    'id': ('Manifes lengkap. Gratis dibaca.', 'Beranda', 'Bantuan'),
    'ja': ('マニフェストの全文。無料で読めます。', 'ホーム', 'サポート'),
    'ko': ('선언문 전문. 무료로 읽으세요.', '홈', '지원'),
    'tr': ('Manifestonun tamamı. Ücretsiz okuyun.', 'Ana sayfa', 'Destek'),
}



# Separate from the author's manifesto. The only CTA is a link to the live Android listing.
APP_NOTE = {
    'en': 'A numbered digital ticket is available as an optional one-time purchase in the Android app.',
    'ru': 'Манифест можно читать бесплатно. В приложении для Android по желанию можно один раз купить цифровой билет со своим номером.',
    'es': 'Leer el manifiesto es gratis. En la aplicación para Android puedes adquirir un billete digital numerado con un único pago opcional.',
    'pt': 'A leitura do manifesto é gratuita. No aplicativo para Android, você pode comprar um bilhete digital numerado com um único pagamento opcional.',
    'fr': 'La lecture du manifeste est gratuite. Si vous le souhaitez, vous pouvez acheter un billet numérique numéroté en un seul paiement dans l’application Android.',
    'de': 'Das Manifest ist kostenlos. In der Android-App kannst du auf Wunsch mit einer einmaligen Zahlung ein nummeriertes digitales Ticket kaufen.',
    'zh': '宣言可免费阅读。你也可以在安卓版应用中一次性付费购买一张带编号的数字票。',
    'ar': 'قراءة البيان مجانية. يمكنك شراء تذكرة رقمية مرقّمة في تطبيق أندرويد بدفعة واحدة إذا رغبت.',
    'hi': 'घोषणापत्र पढ़ना मुफ़्त है। आप चाहें तो Android ऐप में एक बार भुगतान करके अपने नंबर वाला डिजिटल टिकट खरीद सकते हैं।',
    'id': 'Manifesto ini gratis untuk dibaca. Jika mau, Anda bisa membeli tiket digital bernomor dengan sekali bayar di aplikasi Android.',
    'ja': 'マニフェストは無料で読めます。ご希望の方は、Android アプリ内で番号付きのデジタルチケットを一度の支払いで購入できます。',
    'ko': '선언문은 무료로 읽을 수 있습니다. 원하는 경우 Android 앱에서 한 번 결제하여 번호가 있는 디지털 티켓을 구매할 수 있습니다.',
    'tr': 'Manifestoyu ücretsiz okuyabilirsiniz. Dilerseniz Android uygulamasında tek seferlik ödemeyle numaralı bir dijital bilet satın alabilirsiniz.',
}


def app_link(code):
    href = ('https://play.google.com/store/apps/details?id=com.Elsevane.stopthisplanet'
            '&amp;referrer=utm_source%3Dstopthisplanet.com%26utm_medium%3Dwebsite'
            '%26utm_campaign%3Dmanifesto_read')
    return (f'<aside class="app-note"><p>{html.escape(APP_NOTE[code])}</p>'
            f'<a href="{href}" dir="ltr">Stop This Planet · Google Play</a></aside>')


def url(code):
    return BASE + ('/manifesto.html' if code == 'en' else f'/manifesto/{code}/')


def alternate_links(data):
    links = [f'<link rel="alternate" hreflang="{code}" href="{url(code)}">'
             for code in data]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{url("en")}">')
    return '\n'.join(links)


def navigation(data, selected):
    links = []
    for code, entry in data.items():
        current = ' aria-current="page"' if code == selected else ''
        links.append(f'<a href="{url(code)}" hreflang="{code}" lang="{code}"{current}>{html.escape(entry["name"])}</a>')
    return '<nav class="language-links" aria-label="Languages">' + '\n'.join(links) + '</nav>'


def page(code, data):
    entry = data[code]
    intro, home, support = TEXT[code]
    blocks = []
    for section in entry['sections']:
        cls = ' class="callout"' if section['callout'] else ''
        paragraphs = ''.join('<p>' + html.escape(p) + '</p>' for p in section['paragraphs'])
        blocks.append(f'<section{cls}>{paragraphs}</section>')
    article = ''.join(blocks) + '<p class="closing">' + html.escape(entry['enough']) + '</p>'
    direction = ' dir="rtl"' if code == 'ar' else ''
    title = html.escape(entry['title'] + ' — Stop This Planet')
    return f'''<!doctype html>
<html lang="{code}"{direction}><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#080c0f">
<meta name="description" content="{html.escape(intro)} Stop This Planet.">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'">
<link rel="canonical" href="{url(code)}">
{alternate_links(data)}
<link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css">
<title>{title}</title></head><body>
<header class="site-header wrap"><a class="brand" href="/">STOP THIS PLANET<span class="byline">ELSEVANE</span></a><nav><a href="/">{html.escape(home)}</a><a href="mailto:support.elsevane@gmail.com">{html.escape(support)}</a></nav></header>
<main class="reader"><p class="eyebrow">STOP THIS PLANET</p><h1>{html.escape(entry['title'])}</h1>
<p class="reader-intro">{html.escape(intro)}</p>{navigation(data, code)}
<article id="manifesto" lang="{code}"{direction}>{article}</article>
{app_link(code)}</main>
<footer class="wrap"><p class="fine">STOP THIS PLANET · ELSEVANE</p><a href="/privacy.html">Privacy / Конфиденциальность</a></footer>
</body></html>
'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    data = json.loads((ROOT / 'manifesto-data.json').read_text(encoding='utf-8-sig'))
    if set(data) != set(TEXT) or set(data) != set(APP_NOTE):
        raise SystemExit('Language set differs: review before generating')
    expected = {ROOT / f'manifesto/{code}/index.html': page(code, data)
                for code in data if code != 'en'}
    legacy = ROOT / 'manifesto.html'
    source = legacy.read_text(encoding='utf-8-sig')
    source = re.sub(r'\s*<!-- locale-head:start -->.*?<!-- locale-head:end -->\s*', '', source, flags=re.S)
    source = re.sub(r'\s*<!-- locale-nav:start -->.*?<!-- locale-nav:end -->\s*', '', source, flags=re.S)
    source = source.replace('</head>', '\n<!-- locale-head:start -->\n' + alternate_links(data) + '\n<!-- locale-head:end -->\n</head>')
    source = re.sub(r'\s*<article ', '\n<!-- locale-nav:start -->' + navigation(data, 'en') + '<!-- locale-nav:end -->\n<article ', source, count=1)
    # The English reader keeps its existing controls, disclosure and noscript fallback.
    source = re.sub(r'<aside class="app-note">.*?</aside>', '', source, flags=re.S)
    if source.count('</main>') != 1:
        raise SystemExit('Unexpected English reader layout')
    expected[legacy] = source.replace('</main>', app_link('en') + '</main>')
    paths = [BASE + '/', url('en'), BASE + '/privacy.html', BASE + '/account-deletion.html', BASE + '/terms.html']
    paths += [url(code) for code in data if code != 'en']
    expected[ROOT / 'sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join('<url><loc>' + p + '</loc></url>' for p in paths) + '\n</urlset>\n'
    for path, content in expected.items():
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8-sig') != content:
                raise SystemExit(f'Generated file differs: {path.relative_to(ROOT)}')
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8', newline='\n')
    print(f'{"Verified" if args.check else "Rendered"}: 12 static translations, 13 linked languages, {len(paths)} sitemap URLs. Source text unchanged.')


if __name__ == '__main__':
    main()
