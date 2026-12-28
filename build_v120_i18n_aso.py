#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build XO English v1.2.0 Browser Extensions (Chrome / Edge / Firefox) with full 10-locale ASO _locales:
  en, zh_CN, zh_TW, ja, ko, es, fr, de, pt_BR, ru
Validates strict Chrome Web Store & Firefox AMO limits:
  - extName <= 45 chars (Firefox AMO hard cap is 50; CWS is 75)
  - extDesc <= 132 chars (CWS & AMO manifest description hard cap)
Also generates store_aso_10_locales.json for CWS & AMO multi-language store listing fields.
"""
import json
import os
import zipfile
from pathlib import Path

ROOT = Path(r"C:\Users\owenlee\Downloads\Google SEO\xoenglish-chrome-extension")
LOCALES_DIR = ROOT / "_locales"
DIST = ROOT / "dist"
DIST.mkdir(parents=True, exist_ok=True)

LOCALES = {
    "en": {
        "cws_code": "en",
        "amo_code": "en-US",
        "extName": "XO English: Hear Words in TV & Movies",
        "extDesc": "Search 4.89M+ real English lines from TV shows, movies, TED talks & books with timestamps and 4-register usage stats.",
        "actionTitle": "XO English — Search Real TV & Movie Dialogue",
        "ctxMenuTitle": 'Hear "%s" in TV & Movie Clips (XO English)',
        "longDesc": (
            "Stop memorizing isolated dictionary definitions — hear how native speakers actually use any English word, phrasal verb, or idiom in real conversations.\n\n"
            "The official XO English extension connects your browser to XOEnglish.com's 4.89M+ sentence multi-register English corpus spanning 25 TV series, 518 movies, 6,523 TED talks, and 1,197 books.\n\n"
            "KEY FEATURES\n"
            "• Right-Click Context Lookup: Highlight any word or idiom on any webpage, right-click to jump straight to authentic timestamped TV and movie scenes.\n"
            "• Instant 4-Register Breakdown: Check whether an expression belongs in casual TV/film banter, formal TED speeches, or literary books before using it.\n"
            "• Smart Idiom & Pronoun-Slot Matching: Search dictionary forms like \"worth one's while\" or \"break a leg\" and match real spoken inflections automatically.\n"
            "• 100% Free Learning Tools: Practice with IELTS, TOEFL, GRE & BEC vocabulary, 3,676 spoken phrases, and a 60-second real-show listening level test.\n\n"
            "PRIVACY FIRST\n"
            "Zero tracking, zero browsing history access, and no <all_urls> permissions. Queries are sent to xoenglish.com only when you actively search."
        ),
    },
    "zh_CN": {
        "cws_code": "zh_CN",
        "amo_code": "zh-CN",
        "extName": "XO English：美剧电影原声查词与地道表达",
        "extDesc": "划词秒搜 489 万句美剧、电影、TED 演讲与原著真实台词，听原片发音，对比口语/书面 4 语域词频，免费学地道英语。",
        "actionTitle": "XO English — 搜 489 万句美剧电影原声台词",
        "ctxMenuTitle": '在美剧电影原声中听 "%s" (XO English)',
        "longDesc": (
            "别再死记孤立词典释义——直接听母语者在真实美剧和电影对话里怎么说每个英文单词、短语动词和习语。\n\n"
            "XO English 官方扩展直连 489 万句多语域英语语料库，覆盖 25 部热门美剧（老友记、摩登家庭、小谢尔顿、金装律师等）、518 部电影、6,523 场 TED 演讲与 1,197 本经典原著。\n\n"
            "核心功能\n"
            "• 网页划词右键听原片：在任意英文网页选中单词或短语，右键一键直达带精确时间戳的影视原声例句。\n"
            "• 四大语域词频分布：弹窗秒查表达在美剧、电影、TED 演讲与原著中的占比，彻底避开“口语里说古文词”的尴尬。\n"
            "• 智能习语槽位匹配：搜 \"worth one's while\" 等原型短语，自动匹配原片中的真实人称与时态变形。\n"
            "• 备考与听说全免费：覆盖雅思、托福、GRE、BEC、四六级考纲词汇及 60 秒美剧原声盲听定级测试。\n\n"
            "隐私承诺\n"
            "零后台追踪、零浏览记录采集、不申请全站权限，仅在您主动查词时请求 xoenglish.com 公开语料接口。"
        ),
    },
    "zh_TW": {
        "cws_code": "zh_TW",
        "amo_code": "zh-TW",
        "extName": "XO English：美劇電影原聲查詞與道地片語",
        "extDesc": "選詞秒搜 489 萬句美劇、電影、TED 演講與原著真實台詞，聽原片發音，對比口說與書面語域詞頻，免費學道地英語。",
        "actionTitle": "XO English — 搜 489 萬句美劇電影原聲台詞",
        "ctxMenuTitle": '在美劇電影原聲中聽 "%s" (XO English)',
        "longDesc": (
            "別再死背孤立字典定義——直接聽母語者在真實美劇與電影對話中如何說出每個英文單字、片語動詞與慣用語。\n\n"
            "XO English 官方擴充功能直連 489 萬句多語域英語語料庫，涵蓋 25 部熱門影集、518 部電影、6,523 場 TED 演講與 1,197 本英文原著。\n\n"
            "核心功能\n"
            "• 網頁劃詞右鍵聽原片：在任何網頁反白單字或片語，右鍵一鍵跳轉精準時間軸的影視原聲片段。\n"
            "• 四大語域詞頻分析：即時查看該表達在影集、電影、演講與書籍中的出現比例，口說寫作不再誤用古舊詞彙。\n"
            "• 智慧慣用語變形匹配：搜尋原形片語自動對應真實對話中的人稱與時態變化。\n"
            "• 免費備考與聽力測試：支援 IELTS、TOEFL、GRE、多益口說與 60 秒影集原聲盲聽程度測驗。\n\n"
            "隱私至上\n"
            "零背景追蹤、不讀取瀏覽紀錄，僅於您主動搜尋時連線 xoenglish.com。"
        ),
    },
    "ja": {
        "cws_code": "ja",
        "amo_code": "ja",
        "extName": "XO English：海外ドラマ・映画の英語発音検索",
        "extDesc": "海外ドラマ・映画・TED・洋書の489万文からネイティブのリアルな英語表現と発音を一発検索。口語・文語の頻度比較も無料。",
        "actionTitle": "XO English — 海外ドラマ・映画のリアル英語を検索",
        "ctxMenuTitle": 'ドラマ・映画の発音で「%s」を聴く (XO English)',
        "longDesc": (
            "辞書の暗記から卒業し、ネイティブが実際の会話で英単語やイディオムをどう使うのか、海外ドラマや映画の音声で直接体感しましょう。\n\n"
            "XO English 公式拡張機能は、海外ドラマ25作品・映画518本・TEDトーク6,523本・洋書1,197冊からなる489万文の多レジスター英語コーパスにブラウザから直結します。\n\n"
            "主な機能\n"
            "• 右クリックで実例ジャンプ：Webページ上の英単語や熟語を選択し、右クリック一つでタイムスタンプ付きのドラマ・映画シーンへ移動。\n"
            "• 4レジスター頻度分析：その表現が日常会話（ドラマ/映画）向きか、スピーチ（TED）や書き言葉（洋書）向きかをポップアップで瞬時に判定。\n"
            "• 熟語・代名詞スロット自動照合：「worth one's while」などの辞書形から「worth her while」など実際の会話変化形を自動ヒット。\n"
            "• TOEIC・IELTS・英検対策にも無料対応：3,676の口語表現と60秒リスニング診断テストを搭載。\n\n"
            "プライバシー保護\n"
            "閲覧履歴の取得やバックグラウンド追跡は一切ありません。検索時のみ xoenglish.com に接続します。"
        ),
    },
    "ko": {
        "cws_code": "ko",
        "amo_code": "ko",
        "extName": "XO English: 미드·영화 원어민 영어 표현 검색",
        "extDesc": "미드·영화·TED·원서 489만 문장에서 실제 원어민 발음과 예문을 바로 검색하세요. 구어체·문어체 사용 비율까지 무료 확인.",
        "actionTitle": "XO English — 미드·영화 실제 영어 대사 검색",
        "ctxMenuTitle": '미드·영화 원어민 음성으로 "%s" 듣기 (XO English)',
        "longDesc": (
            "사전 뜻만 외우지 말고, 원어민이 실제 미드와 영화 대화에서 단어와 숙어를 어떻게 말하고 쓰는지 바로 들어보세요.\n\n"
            "XO English 공식 확장 프로그램은 미드 25편, 영화 518편, TED 강연 6,523편, 영문 원서 1,197권의 489만 문장 영어 코퍼스를 브라우저에서 바로 연결합니다.\n\n"
            "주요 기능\n"
            "• 드래그 우클릭 바로 듣기: 웹페이지에서 영단어나 이디엄을 드래그하고 우클릭하면 정확한 타임스탬프가 찍힌 미드·영화 장면으로 이동합니다.\n"
            "• 4대 레지스터 빈도 분석: 팝업 창에서 해당 표현이 일상 회화(미드/영화), 연설(TED), 문어체(책) 중 어디서 주로 쓰이는지 비율로 확인하세요.\n"
            "• 스마트 숙어 변형 매칭: 'worth one's while' 같은 기본형을 검색해도 실제 대사의 인칭·시제 변형까지 자동 매칭합니다.\n"
            "• 아이엘츠·토플·토익·영어 회화 무료 학습: 3,676개 핵심 회화 표현과 60초 미드 블라인드 리스닝 테스트 지원.\n\n"
            "개인정보 보호\n"
            "방문 기록 수집이나 백그라운드 추적이 전혀 없으며, 사용자가 직접 검색할 때만 xoenglish.com과 통신합니다."
        ),
    },
    "es": {
        "cws_code": "es",
        "amo_code": "es",
        "extName": "XO English: Inglés Real en Series y Cine",
        "extDesc": "Busca 4,89M+ frases reales de series, películas, charlas TED y libros con audio, marca de tiempo y frecuencia por registro.",
        "actionTitle": "XO English — Buscar inglés real en series y películas",
        "ctxMenuTitle": 'Escuchar "%s" en series y películas (XO English)',
        "longDesc": (
            "Deja de memorizar definiciones aisladas y escucha cómo los hablantes nativos usan cada palabra, phrasal verb o modismo en conversaciones reales.\n\n"
            "La extensión oficial de XO English conecta tu navegador con un corpus gratuito de más de 4,89 millones de líneas de 25 series de TV, 518 películas, 6.523 charlas TED y 1.197 libros.\n\n"
            "FUNCIONES PRINCIPALES\n"
            "• Búsqueda con clic derecho: Selecciona cualquier palabra o expresión en cualquier web y salta directo a escenas reales con marca de tiempo.\n"
            "• Análisis instantáneo en 4 registros: Comprueba en segundos si una expresión es coloquial (series/cine), formal (TED) o literaria (libros).\n"
            "• Coincidencia inteligente de modismos: Busca formas base como \"worth one's while\" y encuentra sus conjugaciones y pronombres reales al instante.\n"
            "• 100% gratuito para IELTS, TOEFL y fluidez diaria: Incluye 3.676 modismos y test auditivo de 60 segundos con diálogos reales.\n\n"
            "PRIVACIDAD PRIMERO\n"
            "Cero rastreo, cero acceso al historial y sin permisos globales. Solo consulta xoenglish.com cuando tú buscas."
        ),
    },
    "fr": {
        "cws_code": "fr",
        "amo_code": "fr",
        "extName": "XO English : Anglais Réel en Séries & Films",
        "extDesc": "Explorez 4,89M+ répliques de séries, films, TED et livres avec horodatage et statistiques de registre oral/écrit, 100% gratuit.",
        "actionTitle": "XO English — Chercher dans les dialogues de séries",
        "ctxMenuTitle": 'Entendre « %s » dans des séries et films (XO English)',
        "longDesc": (
            "Ne mémorisez plus des définitions isolées : écoutez comment les anglophones emploient chaque mot, verbe à particule ou idiome dans de vraies conversations.\n\n"
            "L'extension officielle XO English relie votre navigateur à un corpus de 4,89 millions de phrases issu de 25 séries TV, 518 films, 6 523 conférences TED et 1 197 livres.\n\n"
            "FONCTIONNALITÉS CLÉS\n"
            "• Recherche par clic droit : Surlignez une expression sur n'importe quelle page web et accédez aux extraits vidéo horodatés en un clic.\n"
            "• Répartition sur 4 registres : Vérifiez instantanément si un terme appartient à l'oral courant (séries/films), aux discours (TED) ou à l'écrit littéraire.\n"
            "• Détection intelligente des idiomes : Cherchez une forme canonique comme « worth one's while » pour retrouver ses vraies variantes parlées.\n"
            "• Outils gratuits IELTS, TOEFL & compréhension orale : 3 676 expressions courantes et test d'écoute de 60 secondes.\n\n"
            "RESPECT DE LA VIE PRIVÉE\n"
            "Aucun suivi, aucun accès à votre historique. Les requêtes ne partent vers xoenglish.com que lorsque vous lancez une recherche."
        ),
    },
    "de": {
        "cws_code": "de",
        "amo_code": "de",
        "extName": "XO English: Echtes Englisch aus Serien & Film",
        "extDesc": "Durchsuche 4,89 Mio.+ echte Sätze aus Serien, Filmen, TED-Talks & Büchern mit Zeitstempeln und 4-Register-Statistik. Gratis.",
        "actionTitle": "XO English — Echte Serien- & Filmzitate suchen",
        "ctxMenuTitle": '„%s“ in Serien- & Filmclips hören (XO English)',
        "longDesc": (
            "Höre statt trockener Wörterbuch-Definitionen direkt, wie Muttersprachler englische Wörter, Phrasal Verbs und Idiome in echten Gesprächen verwenden.\n\n"
            "Die offizielle XO English Erweiterung verbindet deinen Browser direkt mit über 4,89 Millionen authentischen Sätzen aus 25 TV-Serien, 518 Filmen, 6.523 TED-Talks und 1.197 Büchern.\n\n"
            "HAUPTFUNKTIONEN\n"
            "• Rechtsklick-Suche: Markiere ein englisches Wort oder Idiom auf einer beliebigen Webseite und springe per Rechtsklick zu echten Szenen mit Zeitstempel.\n"
            "• 4-Register-Analyse im Popup: Prüfe sofort, ob ein Ausdruck eher in Serien/Filmen, TED-Vorträgen oder Büchern vorkommt.\n"
            "• Intelligente Idiom-Erkennung: Suche Grundformen wie „worth one's while“ und finde automatisch alle real gesprochenen Pronomen- und Zeitformen.\n"
            "• 100 % kostenlos für IELTS, TOEFL & Alltag: 3.676 gesprochene Wendungen plus 60-Sekunden-Hörverstehenstest.\n\n"
            "DATENSCHUTZ ZUERST\n"
            "Kein Tracking, kein Zugriff auf den Browserverlauf. Abfragen gehen nur bei aktiver Suche an xoenglish.com."
        ),
    },
    "pt_BR": {
        "cws_code": "pt_BR",
        "amo_code": "pt-BR",
        "extName": "XO English: Inglês Real em Séries e Filmes",
        "extDesc": "Pesquise 4,89M+ falas reais de séries, filmes, palestras TED e livros com áudio, tempo exato e uso em 4 registros. Grátis.",
        "actionTitle": "XO English — Buscar falas reais em séries e filmes",
        "ctxMenuTitle": 'Ouvir "%s" em cenas de séries e filmes (XO English)',
        "longDesc": (
            "Pare de decorar definições soltas de dicionário e ouça como nativos realmente usam cada palavra, phrasal verb ou expressão idiomática em conversas reais.\n\n"
            "A extensão oficial XO English conecta seu navegador a um corpus gratuito com mais de 4,89 milhões de frases de 25 séries de TV, 518 filmes, 6.523 palestras TED e 1.197 livros.\n\n"
            "RECURSOS PRINCIPAIS\n"
            "• Busca com botão direito: Selecione qualquer palavra ou expressão em qualquer site e vá direto para cenas reais com áudio e minutagem exata.\n"
            "• Estatísticas em 4 registros: Veja na hora se uma expressão é mais comum em séries/filmes, palestras TED ou textos literários.\n"
            "• Correspondência inteligente de expressões: Pesquise formas como \"worth one's while\" e encontre variações reais de pronomes e tempos verbais.\n"
            "• 100% grátis para IELTS, TOEFL e fluência: 3.676 expressões faladas e teste auditivo de 60 segundos com diálogos reais.\n\n"
            "PRIVACIDADE EM PRIMEIRO LUGAR\n"
            "Zero rastreamento e zero acesso ao histórico. Consultas só são enviadas ao xoenglish.com quando você pesquisa."
        ),
    },
    "ru": {
        "cws_code": "ru",
        "amo_code": "ru",
        "extName": "XO English: Живой английский из сериалов",
        "extDesc": "Поиск по 4,89 млн реальных фраз из сериалов, фильмов, TED и книг с таймкодами и статистикой 4 стилей речи. Бесплатно.",
        "actionTitle": "XO English — Поиск фраз в сериалах и фильмах",
        "ctxMenuTitle": 'Услышать «%s» в сериалах и фильмах (XO English)',
        "longDesc": (
            "Хватит зубрить сухие определения из словаря — услышьте, как носители языка используют английские слова, фразовые глаголы и идиомы в живой речи.\n\n"
            "Официальное расширение XO English подключает браузер к бесплатному корпусу из 4,89 млн предложений: 25 сериалов, 518 фильмов, 6 523 выступления TED и 1 197 книг.\n\n"
            "КЛЮЧЕВЫЕ ВОЗМОЖНОСТИ\n"
            "• Поиск по правому клику: выделите любое слово или идиому на сайте и откройте реальные сцены из сериалов и фильмов с точными таймкодами.\n"
            "• Частотность по 4 регистрам: мгновенно проверяйте, где фраза звучит естественно — в разговорных сериалах и кино, выступлениях TED или книгах.\n"
            "• Умный поиск идиом: ищите словарную форму вроде «worth one's while» и находите живые разговорные формы с разными местоимениями и временами.\n"
            "• Бесплатно для IELTS, TOEFL и аудирования: 3 676 разговорных выражений и 60-секундный тест восприятия на слух.\n\n"
            "ПРИВАТНОСТЬ\n"
            "Без трекинга и доступа к истории браузера. Запросы отправляются на xoenglish.com только при вашем поиске."
        ),
    },
}

# Validate all length limits strictly
for loc, d in LOCALES.items():
    assert len(d["extName"]) <= 45, f"{loc} extName too long ({len(d['extName'])}): {d['extName']}"
    assert len(d["extDesc"]) <= 132, f"{loc} extDesc too long ({len(d['extDesc'])}): {d['extDesc']}"
    assert "%s" in d["ctxMenuTitle"], f"{loc} ctxMenuTitle missing %s"
    loc_dir = LOCALES_DIR / loc
    loc_dir.mkdir(parents=True, exist_ok=True)
    msgs = {
        "extName": {"message": d["extName"]},
        "extDesc": {"message": d["extDesc"]},
        "actionTitle": {"message": d["actionTitle"]},
        "ctxMenuTitle": {"message": d["ctxMenuTitle"]},
    }
    (loc_dir / "messages.json").write_text(
        json.dumps(msgs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

# Write store_aso_10_locales.json
(ROOT / "store_aso_10_locales.json").write_text(
    json.dumps(LOCALES, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)

# Update manifest.json to v1.2.0 with default_locale & __MSG_*__
manifest = {
    "manifest_version": 3,
    "default_locale": "en",
    "name": "__MSG_extName__",
    "short_name": "XO English",
    "version": "1.2.0",
    "description": "__MSG_extDesc__",
    "homepage_url": "https://www.xoenglish.com/",
    "icons": {
        "16": "icons/icon16.png",
        "32": "icons/icon32.png",
        "48": "icons/icon48.png",
        "128": "icons/icon128.png",
    },
    "action": {
        "default_title": "__MSG_actionTitle__",
        "default_popup": "popup.html",
        "default_icon": {
            "16": "icons/icon16.png",
            "32": "icons/icon32.png",
            "48": "icons/icon48.png",
            "128": "icons/icon128.png",
        },
    },
    "background": {
        "service_worker": "background.js"
    },
    "permissions": [
        "contextMenus"
    ],
    "host_permissions": [
        "https://www.xoenglish.com/*"
    ],
}
(ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# Update background.js to use localized context menu title
bg_js = '''const MENU_ID = "xoenglish-lookup";

function getMenuTitle() {
  try {
    if (chrome && chrome.i18n && chrome.i18n.getMessage) {
      const m = chrome.i18n.getMessage("ctxMenuTitle");
      if (m && m.indexOf("%s") >= 0) return m;
    }
  } catch (e) {}
  return 'Hear "%s" in TV & Movie Clips (XO English)';
}

function ensureContextMenu() {
  chrome.contextMenus.removeAll(() => {
    chrome.contextMenus.create({
      id: MENU_ID,
      title: getMenuTitle(),
      contexts: ["selection"]
    });
  });
}

chrome.runtime.onInstalled.addListener(ensureContextMenu);
if (chrome.runtime.onStartup) {
  chrome.runtime.onStartup.addListener(ensureContextMenu);
}

chrome.contextMenus.onClicked.addListener((info) => {
  if (info.menuItemId !== MENU_ID || !info.selectionText) return;
  const query = info.selectionText.trim().slice(0, 120);
  if (!query) return;
  const targetUrl = "https://www.xoenglish.com/search/?q=" + encodeURIComponent(query);
  chrome.tabs.create({ url: targetUrl });
});
'''
(ROOT / "background.js").write_text(bg_js, encoding="utf-8")

# Sync corpus figure 4.84M+ -> 4.89M+ in popup.html and popup.js
for fn in ("popup.html", "popup.js"):
    p = ROOT / fn
    txt = p.read_text(encoding="utf-8")
    p.write_text(txt.replace("4.84M+", "4.89M+"), encoding="utf-8")

# Build both v1.2.0 zips including _locales/*/messages.json
BASE_FILES = [
    "background.js",
    "popup.html",
    "popup.css",
    "popup.js",
    "LICENSE",
    "icons/icon16.png",
    "icons/icon32.png",
    "icons/icon48.png",
    "icons/icon128.png",
] + [f"_locales/{loc}/messages.json" for loc in LOCALES]

chrome_zip = DIST / "xoenglish-chrome-edge-v1.2.0.zip"
with zipfile.ZipFile(chrome_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    for rel in BASE_FILES:
        zf.write(ROOT / rel, rel)

ff_manifest = json.loads(json.dumps(manifest))
ff_manifest["background"] = {"scripts": ["background.js"]}
ff_manifest["browser_specific_settings"] = {
    "gecko": {
        "id": "extension@xoenglish.com",
        "strict_min_version": "109.0",
        "data_collection_permissions": {
            "required": ["none"]
        },
    }
}
ff_zip = DIST / "xoenglish-firefox-v1.2.0.zip"
with zipfile.ZipFile(ff_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("manifest.json", json.dumps(ff_manifest, ensure_ascii=False, indent=2) + "\n")
    for rel in BASE_FILES:
        zf.write(ROOT / rel, rel)

print("ALL 10 LOCALES VALIDATED & BUILT:")
for loc, d in LOCALES.items():
    print(f"  {loc:5s} | name({len(d['extName']):2d}/45)={d['extName']} | desc({len(d['extDesc']):3d}/132)")
print(f"BUILT CHROME/EDGE: {chrome_zip} ({chrome_zip.stat().st_size:,} bytes)")
print(f"BUILT FIREFOX AMO: {ff_zip} ({ff_zip.stat().st_size:,} bytes)")
