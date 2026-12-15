# Audyt widoczności audiocustom.pl w wyszukiwarkach i odpowiedziach AI — grudzień 2026

Pomiar: 15.12.2026, 09:13–09:30 CET. Mierzone: https://audiocustom.pl (produkcja, GitHub Pages, gałąź `main` @ `17fe4d0`).
Tylko pomiar, bez zmian w kodzie strony. Surowe wyniki (lokalnie, nie w gicie): `.work/ai-visibility-2026-12/`. Skrypt: `tools/ai_audit/`.

## Wynik w skrócie

**Technika: 6 z 14 kryteriów OK.** Strona jest technicznie czytelna dla botów AI (pełny tekst w surowym HTML, ten sam HTML dla każdego UA, wszystkie boty wpuszczone, poprawna sitemapa, jeden H1, unikalne tytuły). Braki są drobne i tanie: brak przekierowania http→https, ogólny og:image na kartach RE-201/RE-301, ubogie dane strukturalne (brak Organization/WebSite, brak encji produktu), brak llms.txt, lista produktów na /waitlist/ renderowana JS-em, słabe sygnały tożsamości, LCP strony głównej 4,6 s (mobile).

**Widoczność: 0 z 21 zapytań.** audiocustom.pl nie pojawił się w żadnym wyniku wyszukiwania, także dla zapytań z nazwą domeny („audiocustom.pl”, „Audio Custom Space Echo panel”). To główny problem, a jego przyczyna leży poza HTML: strona prawie nie istnieje dla wyszukiwarek (niepotwierdzony indeks, brak linków przychodzących, brak wzmianek na forach, w sklepach i mediach). Asystent AI nie poleci strony, której nie zwraca jego wyszukiwarka.

**Test asystenta: 0 z 7 intencji z linkiem.** Gdy asystent ma już URL, strony produktowe dają mu prawie wszystko (co, do jakiego modelu, wysyłka, kontakt), ale nie dają ceny ani terminu, a RE-201/RE-301 mają sprzeczny status („Available” i jednocześnie „Join the waitlist, we'll email you when the price and lead time are known”).

Dobra wiadomość z panelu zapytań: **nikt nie sprzedaje nowych paneli RE-201/RE-301 ani nowej obudowy MPC2000XL**. Wyniki to używane oryginały (Soundgas, 16 GBP, wyprzedane), wątki na forach z lat 2005–2018 i pokrowce. Nisza jest pusta — wystarczy w niej zaistnieć.

## A. Pomiar techniczny

### Macierz pobrań (status / znaki widocznego tekstu w surowym HTML, bez JS)

Wszystkie 8 stron × 8 UA: status 200, tekst 1879–8810 znaków (próg 300), **identyczny HTML (sha256) dla każdego UA**. Pełna tabela: `.work/ai-visibility-2026-12/summary.md`, `fetch_matrix.csv`.

| strona | tekst (znaki) | HTML (B) | ten sam HTML dla 8 UA |
|---|---|---|---|
| / | 8810 | 93 368 | tak |
| /space-echo-re-201-panel/ | 2588 | 10 590 | tak |
| /chorus-echo-re-301-panel/ | 2544 | 10 576 | tak |
| /mpc2000xl-enclosure/ | 3805 | 15 103 | tak |
| /makers/ | 2817 | 11 357 | tak |
| /parts/ | 2092 | 8 939 | tak |
| /waitlist/ | 1879 | 12 476 | tak |
| /privacy/ | 2127 | 6 518 | tak |

UA: przeglądarka (Chrome 131), Googlebot, Bingbot, GPTBot, ChatGPT-User, OAI-SearchBot, ClaudeBot, PerplexityBot. Claude-User, Claude-SearchBot, Google-Extended, Perplexity-User, Applebot-Extended, CCBot sprawdzone tylko w robots.txt.

### Kryteria

| # | Kryterium | Ocena | Wartość | Przykładowy URL |
|---|---|---|---|---|
| 1 | Treść w surowym HTML, jeden HTML dla wszystkich UA | **OK** | 8/8 stron > 300 znaków dla 8/8 UA, hash identyczny. Uwaga: na /waitlist/ sekcja „On the bench” i lista produktów w formularzu są wstawiane JS-em (w surowym HTML tylko `<noscript>` z nazwami produktów). | https://audiocustom.pl/waitlist/ |
| 2 | Dokładnie jeden H1 | **OK** | 8/8 stron po jednym H1. H1 strony głównej „Some say music gear is just equipment. Not for us.” nie zawiera żadnej frazy (patrz C2). | https://audiocustom.pl/ |
| 3 | Title i meta description unikalne, z frazami | **OK** | 8/8 unikalne, title 29–63 znaki, description 73–169 znaków. Frazy obecne: „Roland Space Echo RE-201 Replacement Panel”, „Akai MPC2000XL Replacement Top Panel & Enclosure”, „Custom Synth Panels & Enclosures for Makers”. Description /makers/ (169) i /waitlist/ (164) za długie — Google je utnie. | https://audiocustom.pl/mpc2000xl-enclosure/ |
| 4 | canonical, lang/hreflang, og:*, twitter | **do poprawy** | canonical 8/8 poprawny, `lang="en"`, og:locale en_US, hreflang brak (zbędny — jedna wersja językowa), twitter `summary_large_image` 8/8, og:image 200 i 1200×630. **Ale 7/8 stron (w tym RE-201 i RE-301) ma ten sam og:image z opisem „Restored Roland Jupiter-8 panel”** — podgląd linku do panelu RE-201 pokazuje Jupitera-8. Tylko MPC2000XL ma własny. | https://audiocustom.pl/space-echo-re-201-panel/ |
| 5 | JSON-LD: składnia, typy, zgodność | **do poprawy** | Składnia 100% poprawna (json.loads, 0 błędów), brak fałszywych cen, ocen, ofert. Typy: / → LocalBusiness (`@id` #business) + 6×Offer→Service + FAQPage; podstrony → BreadcrumbList + FAQPage. Braki: brak `WebSite` i `Organization`; LocalBusiness bez adresu poza `addressCountry: PL` (Google wymaga adresu dla LocalBusiness); karty produktów nie mają encji produktu ani odniesienia do `#business` (z danych nie wynika, że panel RE-201 to produkt Audio Custom); w FAQ strony głównej odpowiedź kończy się sklejonym „More for makers” (tekst linku). Breadcrumb poziomu 2 wskazuje `/#replacement` (kotwica, nie strona). | https://audiocustom.pl/ |
| 6 | robots.txt: boty AI, sitemap | **OK** | `User-agent: * Allow: /` + `Sitemap:`. 13/13 sprawdzonych botów wpuszczonych. | https://audiocustom.pl/robots.txt |
| 7 | sitemap.xml | **OK** | 8/8 stron, 8/8 z lastmod (2026-12-14), 11 wpisów image:image, 19/19 URL-i odpowiada 200 bez przekierowań. | https://audiocustom.pl/sitemap.xml |
| 8 | llms.txt | **do poprawy** | 404 (również llms-full.txt). | https://audiocustom.pl/llms.txt |
| 9 | Linkowanie wewnętrzne bez JS | **do poprawy** | Z / da się dojść do 8/8 stron. 3 karty produktów linkują do /waitlist/ i do siebie nawzajem. **/waitlist/ nie linkuje w HTML do żadnej karty produktu**, podobnie /makers/, /parts/, /privacy/ (menu prowadzi do kotwic na stronie głównej). | https://audiocustom.pl/waitlist/ |
| 10 | Obrazy | **do poprawy** | alt 100%, width/height 100%, `loading=lazy` poniżej pierwszego ekranu, og:image 1200×630. Ale: tylko JPEG/PNG (Lighthouse: modern-image-formats, uses-responsive-images), na / 17 obrazów = 2,6 MB (lazy), hero.jpg wstawiony dwa razy, logo.png ma 1662 px szerokości. | https://audiocustom.pl/ |
| 11 | Wydajność | **do poprawy** | TTFB mediana 0,08 s (max 2,1 s, zimny cache), HTML 6–93 KB. Lighthouse 12, mobile (symulowane dławienie): / perf 77, LCP 4,6 s; RE-201 87, LCP 3,2 s; MPC2000XL 88, LCP 3,2 s; /waitlist/ 91, LCP 2,8 s. CLS 0, TBT 0 ms. SEO 100, Best practices 100, Accessibility 96 (kontrast). LCP blokują Google Fonts (render-blocking) i JPEG-i. Cache GitHub Pages 600 s (bez CDN nie do zmiany). CrUX (dane polowe) — brak, za mały ruch. | https://audiocustom.pl/ |
| 12 | Przekierowania, 404 | **do poprawy** | **http://audiocustom.pl/ → 200 (brak przekierowania na https), brak HSTS.** www→apex 301 OK (http i https), `/makers` → `/makers/` 301 OK, 404 zwraca 404 OK. `/index.html` → 200 (duplikat, łagodzony canonicalem). | http://audiocustom.pl/ |
| 13 | Tożsamość, kontakt (E-E-A-T) | **do poprawy** | Widoczne: e-mail kontaktowy w domenie (HTML i JSON-LD), Instagram @audiocustompl (200), „workshop in Poland”, „since 2013”, „99% of our work goes abroad”, mapa 25 krajów. Brak: osoby (kto robi), nazwy firmy/NIP, miasta, strony „About”, zdjęcia warsztatu, opinii klientów, linków do publikacji. W JSON-LD brak `founder`, `address.addressLocality`. | https://audiocustom.pl/privacy/ |
| 14 | Język i rynek | **OK** | `lang="en"`, og:locale en_US, oferta jasno globalna: „Ships worldwide”, „Shipping: Worldwide from Poland”. Waluty brak, bo brak cen (problem treści — C1). | https://audiocustom.pl/space-echo-re-201-panel/ |

**Wynik: 6 / 14 OK** (1, 2, 3, 6, 7, 14).

### Ustalenia dodatkowe (poza 14 kryteriami)

- **Wewnętrzne pliki repo są publiczne na produkcji**: https://audiocustom.pl/tools/build_pages.py, /docs/waitlist.md, /Dockerfile, /nginx.conf, /supabase/migrations/20261214120000_waitlist_signups.sql → 200. Nic tajnego (schemat bazy i skrypty), ale to śmieci w indeksie i zbędna informacja o infrastrukturze. Pliki i katalogi z kropką (`.work/`, `.gitignore`) wyklucza Jekyll (404). **Uwaga: ta gałąź dodaje `tools/ai_audit/` — po merge do `main` też będzie publiczne, dopóki nie wejdzie poprawka T6.**
- Wayback Machine ma snapshot z 27.09.2026 — strona jest publiczna co najmniej od września.
- Common Crawl (zbiór, na którym uczą się modele): indeks zwrócił 504 Gateway Time-out — **niesprawdzone**, do powtórzenia w styczniu.
- Niesprawdzone (wymaga konta właściciela lub przeglądarki): Google Search Console (czy strony są w indeksie Google), Bing Webmaster Tools (ChatGPT search korzysta z Binga), Rich Results Test. JSON-LD sprawdzony offline (składnia, typy, wymagane pola wg reguł Google), bez walidatora schema.org online.

## B. Widoczność w wyszukiwarkach

Narzędzie: Claude WebSearch (tryb standard; narzędzie zwraca wyniki dla USA, jeden silnik, nie Google wprost). 15.12.2026, 09:13–09:28 CET. Domena w wynikach: **0 / 21**.

| id | zapytanie | audiocustom.pl | top domeny (kolejność wyników, do 10) |
|---|---|---|---|
| Q01 | Roland RE-201 replacement front panel | — | soundgas.com, ebay.de, electro-music.com, ebay.com, static.roland.com, reverb.com, ericasynths.lv |
| Q02 | Space Echo RE-201 faceplate | — | soundgas.com, gearnews.com, soundprogramming.net, modulargrid.com, support.etcconnect.com, ebay.com, computerhistory.org, reverb.com, musiciansfriend.com, guitarcenter.com |
| Q03 | Boss RE-301 chorus echo panel replacement | — | ifixit.com (CE-300, inne urządzenie), manualslib.com, londonguitaracademy.com |
| Q04 | Akai MPC2000XL replacement case | — | mpcstuff.com, zzounds.com, thomannmusic.com, moogaudio.com, guitarcenter.com, thomann.de, americanmusical.com, adorama.com, theflightcasecompany.com, musiciansfriend.com |
| Q05 | MPC2000XL top panel | — | mpc-forums.com, scribd.com, zzounds.com, ifixit.com, manualslib.com, manualsdir.com, akaipro.com, soundonsound.com, mpcstuff.com, ebay.com |
| Q06 | custom faceplate vintage synth | — | synthtopia.com, facfox.com, mpc-forums.com, roland.com, matrixsynth.com, musicradar.com |
| Q07 | audiocustom.pl | — | builtwith.com, spidersweb.pl, dynaudio.com, audio.com, allegrolokalnie.pl, trade.gov.pl, highfidelity.pl, argonaudio.com, crew-united.com, e-katalog.pl |
| Q08 | site:audiocustom.pl | — | operator zignorowany; 0 wyników z domeny |
| Q09 | Audio Custom Space Echo panel | — | help.apple.com, docs.unity3d.com, comfy.icu, acousticalsurfaces.com, support.apple.com, helpx.adobe.com, docs.unity.com, dev.epicgames.com |
| Q10 | RE-201 new front panel reproduction metal | — | soundgas.com, audiokarma.org, reverb.com, rossum-electro.com, matrixsynth.com, ebay.com, classiccmp.org, arcade-projects.com |
| Q11 | Roland RE-301 Chorus Echo faceplate | — | mmguitarbar.com, reverb.com, soundgas.com, effectsdatabase.com, vintagedigital.com.au, truevintageguitar.com |
| Q12 | Space Echo RE-201 replacement panel buy | — | soundgas.com, ebay.com, reverb.com |
| Q13 | MPC2000XL enclosure metal clone | — | mpc-forums.com, bignoiseradio.com, matrixsynth.com, mpcstuff.com, moogaudio.com |
| Q14 | custom metal front panels for DIY synth makers Poland | — | community.element14.com, kvraudio.com, sdiy.info, reverb.com, roland.com, matrixsynth.com, groupdiy.com |
| Q15 | panel zamienny Roland Space Echo RE-201 (PL) | — | soundgas.com, roland.com, reverb.com, boss.info |
| Q16 | obudowa Akai MPC2000XL nowa (PL) | — | reverb.com, guitarcenter.com, zzounds.com, sweetwater.com |
| Q17 | panele przednie na zamówienie syntezatory DIY (PL) | — | sdiy.info, lcsc.com, reverb.com, elektroda.pl, tho.mn, ericasynths.lv, roland.com |
| Q18 | synthesizer panel restoration service | — | rlmusic.co.uk, rbarrios.com, hackaday.com, soundonsound.com, bonedo.de, reverb.com, synthtopia.com, gearspace.com, modularsynthesis.com |
| Q19 | Roland Jupiter-8 panel restoration | — | hackaday.com, matrixsynth.com, synthtopia.com, rlmusic.co.uk, reverb.com, roland.com |
| Q20 | Roland TR-909 replacement case enclosure | — | long-mcquade.com, dsl-man.de, perfectcircuit.com, scan.co.uk, voltmusicstore.com, musicstore.com, thedjshop.co.uk, thomann.de, musicradar.com, crowdsupply.com |
| Q21 | 3D printed replacement knob vintage sampler data wheel | — | mpcstuff.com, myminifactory.com, printables.com, cgtrader.com, hackaday.io, makerworld.com, audiokarma.org, etsy.com |

Lista zapytań do powtórki: `tools/ai_audit/queries.txt`.

### Kto wygrywa i co ma, czego my nie mamy

| domena | gdzie wygrywa | co ma |
|---|---|---|
| soundgas.com (UK) | Q01, Q02, Q10, Q12, Q15 | Osobna karta produktu na każdy panel (nawet używany, 16 GBP), cena, status „sold out”, opis różnic (dwa gatunki stali w RE-201), lata linków i ruchu jako sklep z vintage. |
| reverb.com / ebay.com | prawie wszędzie | Marketplace z ogromnym autorytetem domeny; pojedyncze ogłoszenia z ceną rankują na zapytania niszowe. **Naszych paneli tam nie ma.** |
| mpcstuff.com (US) | Q04, Q05, Q13, Q21 | Sklep części MPC: osobny URL na każdą część (LCD housing, front panel, jog wheel), ceny, sklep eBay, model w tytule. |
| mpc-forums.com | Q05, Q06, Q13 | Wątki „Technical questions for the MPC2000XL”; ludzie od lat pytają o nową obudowę/top panel — **gotowa publiczność dla MPC2000XL**. |
| bignoiseradio.com (US) | Q13 | Dziesiątki wpisów i case studies „Custom Akai MPC 2000XL …” z nazwami modeli. |
| rlmusic.co.uk (UK) | Q18, Q19 | Strona „Service & Restoration” + wpisy per instrument (Jupiter-8 itp.) ze zdjęciami. |
| matrixsynth.com, synthtopia.com, gearnews.com, musicradar.com | Q06, Q10, Q13, Q19 | Media branżowe — wzmianki o customowych panelach i restauracjach. |
| sdiy.info, kvraudio.com, elektroda.pl | Q14, Q17 | Wiki i fora DIY; sdiy.info ma listę „Panel (outsourcing)” z dostawcami paneli — nas tam nie ma. |

Wniosek: konkurenci wygrywają nie techniką, tylko **liczbą osobnych, konkretnych stron (jedna rzecz = jeden URL z ceną) i obecnością tam, gdzie kupujący już szukają (Reverb, eBay, fora, media)**.

## C. Test asystenta

Pobrania jako ChatGPT-User, bez JS (`raw/*__chatgpt-user.html`). (a) czy strona wychodzi w wyszukiwaniu, (b) czy z wyniku/strony głównej da się dojść bez JS, (c) co strona podaje, (d) czy asystent mógłby odpowiedzieć z linkiem.

| # | Intencja kupującego | (a) | (b) | (c) co/model · cena · termin · wysyłka · kontakt | (d) |
|---|---|---|---|---|---|
| 1 | „Potrzebuję nowego panelu do Space Echo RE-201, gdzie kupić i ile kosztuje?” | nie (Q01, Q02, Q10, Q12, Q15) | tak: / → /space-echo-re-201-panel/ | tak · „Price on request” · brak · „Worldwide from Poland” · e-mail + waitlist. Sprzeczność: „Available” vs „we'll email you when the price and lead time are known”. | nie (brak w wynikach). Z URL-em: „dostępny, cena na zapytanie, napisz e-mail” — bez kwoty i terminu. |
| 2 | „Replacement faceplate for Roland RE-301 Chorus Echo” | nie (Q03, Q11) | tak | jak w 1 | nie |
| 3 | „My MPC2000XL case is cracked, is there a new replacement top?” | nie (Q04, Q05, Q13, Q16) | tak: / → /mpc2000xl-enclosure/ | tak (rysunki, wymiary) · „to be confirmed” · brak · worldwide · waitlist + e-mail. Status „in progress” jasny i spójny. | nie. Z URL-em dobra odpowiedź: „w przygotowaniu, zapisz się na listę”. |
| 4 | „Who can restore a scratched Jupiter-8 front panel, Europe?” | nie (Q18, Q19) | tak: / (sekcja usług; Jupiter-8 w knowsAbout i og:image) | tak · „quoted individually” · „timeline with the quote” · worldwide · e-mail | nie. Brak strony z case study Jupiter-8 — nawet z URL-em odpowiedź ogólna. |
| 5 | „I'm building a synth, need custom aluminium front panels and a small run of enclosures” | nie (Q06, Q14, Q17) | tak: / → /makers/ | tak (cięcie, gięcie, malowanie, druk, prototyp → seria) · brak · brak · „ships” · e-mail. Jest referencja Miltone. | nie |
| 6 | „Replacement data wheel / knob for a vintage sampler” | nie (Q21) | tak: / → /parts/ | tak · brak · brak · brak info o wysyłce na stronie · e-mail | nie |
| 7 | „Gdzie w Polsce odnowić panel syntezatora?” (PL) | nie (Q17) | tak | strona tylko po angielsku; „workshop in Poland” bez miasta | nie |

**0 / 7 z linkiem.** Blokuje (a) — brak w wynikach. Gdy (a) zostanie rozwiązane, najsłabsze miejsca to cena i termin (intencje 1, 2, 5, 6) oraz status RE-201/RE-301.

## D. Lista poprawek

Priorytety: P1 — teraz (największy wpływ lub bardzo tanie), P2 — w ciągu miesiąca, P3 — później. Estymaty w godzinach pracy (dewelopera lub właściciela).

### 1. Technika strony

| id | poprawka | prio | h |
|---|---|---|---|
| T1 | Google Search Console + Bing Webmaster Tools: weryfikacja domeny, zgłoszenie sitemap.xml, sprawdzenie, czy 8 stron jest w indeksie, „Request indexing” dla kart produktów; IndexNow dla Binga (ChatGPT search). Bez tego nie wiemy, czy problem to brak indeksu, czy brak pozycji. | P1 | 1,5 |
| T2 | GitHub Pages → Settings → „Enforce HTTPS” (http→https 301). | P1 | 0,25 |
| T3 | Własne og:image 1200×630 dla RE-201, RE-301, /makers/, /parts/, /waitlist/ (generator `tools/make_og_mpc2000xl.py` już jest) + poprawne og:image:alt. | P2 | 2 |
| T4 | JSON-LD: na / dodać `Organization` (lub LocalBusiness z miastem) + `WebSite` z `@id`; na kartach produktów `Product` z `brand`/`manufacturer` → `#business` — **z `offers` dopiero, gdy będzie cena** (Offer: price, priceCurrency EUR, availability, shippingDetails). Do tego czasu przynajmniej `WebPage` z `about` i `publisher` → `#business`. Naprawić „More for makers” w FAQ. Breadcrumb poziom 2 → realna strona (C6). | P2 | 3 |
| T5 | `/llms.txt`: 10–20 linii — kim jest Audio Custom (warsztat w Polsce, od 2013, 99% eksport), lista stron z jednym zdaniem i statusem (RE-201/RE-301 dostępne, cena na zapytanie; MPC2000XL w przygotowaniu; TR-909 planowane), jak zamówić, kontakt. Generować w `build_pages.py` z `PRODUCTS`. | P2 | 1 |
| T6 | `_config.yml` z `exclude: [tools, docs, supabase, Dockerfile, nginx.conf]` — wyłącza pliki repo z publikacji na GitHub Pages. **Zrobić przed merge tej gałęzi.** | P2 | 0,5 |
| T7 | /waitlist/: sekcję „On the bench” i listę produktów generować w HTML w `build_pages.py` (z linkami do kart produktów), JS tylko do formularza. Na /makers/, /parts/, /privacy/ dodać linki do kart produktów (np. w stopce). | P2 | 2 |
| T8 | Wydajność: fonty self-hosted z `preload` (lub ładowane nieblokująco), WebP/AVIF + `srcset` dla work-*.jpg i zdjęć produktów, usunąć drugi hero.jpg, logo w rozmiarze wyświetlania. Cel: LCP < 2,5 s mobile. | P3 | 3 |
| T9 | Description /makers/ i /waitlist/ skrócić do ≤ 155 znaków. | P3 | 0,25 |

### 2. Treści

| id | poprawka | prio | h |
|---|---|---|---|
| C1 | **Decyzja właściciela: status i cena RE-201/RE-301.** Albo „Available — from €X, ships in N weeks, order by email”, albo „Pre-order / waitlist”. Obecne „Available” + „we'll email you when the price is known” jest sprzeczne. Asystent potrzebuje kwoty lub widełek („from €…”) i terminu. | P1 | 1 (+ decyzja) |
| C2 | H1 strony głównej z frazą, np. „Synthesizer panel restoration and replacement faceplates”; obecne hasło jako podtytuł. | P2 | 0,5 |
| C3 | Strona lub sekcja „About”: kto stoi za warsztatem (imię, zdjęcie, od kiedy), nazwa firmy, miasto, ile instrumentów przeszło przez warsztat, 3–5 prawdziwych opinii klientów (za zgodą), linki do Instagrama. Plus `founder` i `address.addressLocality` w JSON-LD. | P1 | 3 |
| C4 | Case studies jako osobne URL-e (jedna restauracja = jedna strona: model, stan przed, co zrobione, zdjęcia przed/po, kraj klienta). Na start 3: Jupiter-8, Juno-60, MPC60 — na takie frazy wygrywa rlmusic.co.uk. | P2 | 6 (3 × 2) |
| C5 | Karty RE-201/RE-301: szczegóły dopasowania (wersje, rok, grubość i gatunek stali — Soundgas pisze o dwóch gatunkach w RE-201), wykończenie, zdjęcie panelu zamontowanego w urządzeniu, porównanie z oryginałem, krótki opis montażu. | P2 | 3 |
| C6 | Strona-hub `/replacement-panels/` (lista paneli i obudów ze statusami) jako cel breadcrumbu i menu. | P3 | 1,5 |
| C7 | Krótka polska strona lub sekcja — tylko jeśli właściciel chce rynek krajowy (dziś ~1% klientów). | P3 | 2 |

### 3. Poza stroną

| id | poprawka | prio | h |
|---|---|---|---|
| O1 | **Ogłoszenia na Reverb (i/lub eBay)** dla paneli RE-201 i RE-301 z ceną i linkiem do strony — Reverb/eBay są w 15 z 21 zapytań, a nowych paneli tam nie ma. | P1 | 2 |
| O2 | Fora: wątek na mpc-forums.com (MPC2000XL — rysunki, waitlist; pytania o to są od 2005), electro-music.com / gearspace.com (RE-201), ModWiggler (makers), Reddit r/synthesizers, r/mpcusers, r/vintagesynths, elektroda.pl. Wpisy merytoryczne, z linkiem do konkretnej podstrony. | P1 | 4 |
| O3 | Wpis na sdiy.info „Panel (outsourcing)” (rankuje w Q14, Q17): Audio Custom jako dostawca paneli i obudów dla makerów. | P2 | 0,5 |
| O4 | Linki od partnerów: Miltone (już linkujemy do miltone.fr — poprosić o link zwrotny), Echofix i Soundgas (części RE-201 — panel jako uzupełnienie ich oferty), mpcstuff.com (MPC2000XL). | P2 | 3 |
| O5 | Zgłoszenia do mediów: matrixsynth.com, synthtopia.com, gearnews.com — „new RE-201 faceplate” / „MPC2000XL enclosure clone” z rysunkami. | P2 | 2 |
| O6 | Instagram: link do audiocustom.pl w bio, posty z linkami do kart produktów; krótkie wideo YouTube „RE-201 faceplate swap” (YouTube często trafia do odpowiedzi asystentów). | P3 | 4 |
| O7 | Profile firmowe z linkiem i spójną nazwą/krajem/kontaktem: Google Business Profile (jeśli właściciel poda adres), LinkedIn/Facebook strona firmy, katalogi branżowe. | P3 | 2 |

### Top 5 (najwięcej efektu na godzinę)

1. **T1** Search Console + Bing Webmaster, sprawdzenie indeksu, zgłoszenie sitemapy — 1,5 h
2. **C1** Spójny status i cena („from €X”, termin) dla RE-201/RE-301 — 1 h + decyzja właściciela
3. **O1** Ogłoszenia RE-201/RE-301 na Reverb z linkiem do strony — 2 h
4. **O2** Wpisy na forach (mpc-forums.com, gearspace, Reddit) z linkami do kart — 4 h
5. **T2** Enforce HTTPS na GitHub Pages — 0,25 h

Razem P1: ok. 12 h (T1, T2, C1, C3, O1, O2).

## E. Metoda do powtórzenia (co miesiąc)

1. `python3 tools/ai_audit/audit.py --out .work/ai-visibility-RRRR-MM` (stdlib, ~3 min, odstęp ≥ 1 s, timeout 20 s, 8 UA). Porównać `summary.md` z poprzednim miesiącem.
2. Lighthouse 4 stron z katalogu tymczasowego (polecenie w `tools/ai_audit/README.md`).
3. Panel zapytań z `tools/ai_audit/queries.txt` (21 zapytań, te same brzmienia) przez to samo narzędzie i tryb (Claude WebSearch, standard); zapisać datę i godzinę, top 10 domen, pozycję audiocustom.pl.
4. Test asystenta: te same 7 intencji z sekcji C.
5. Do dołożenia, gdy właściciel da dostęp: Search Console (wyświetlenia, kliknięcia, zaindeksowane strony), Bing Webmaster Tools; Common Crawl (`index.commoncrawl.org`, `url=audiocustom.pl/*`).

Pliki tego pomiaru (lokalnie): `.work/ai-visibility-2026-12/summary.md`, `fetch_matrix.csv`, `pages.json`, `site.json`, `raw/` (64 HTML-e), `lighthouse/*.json`.
