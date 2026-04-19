# Wordle Resolver

Pomocnik do rozwiązywania gier typu Wordle — w języku polskim i angielskim, dla słów od 4 do 11 liter.

**Używaj online:** https://blackbetty312.github.io/wordle-resolver/

---

## Jak używać

1. Wpisz słowo, które właśnie odgadłeś w grze Wordle
2. Kliknij każdą literę, żeby ustawić kolor zgodny z odpowiedzią gry:
   - **Zielony** — litera jest na właściwym miejscu
   - **Żółty** — litera jest w słowie, ale nie na tym miejscu
   - **Szary** — litery nie ma w słowie
   - **Shift + klik** — ustawia zielony od razu
3. Podpowiedzi pojawiają się automatycznie po wpisaniu pełnego wiersza
4. Kliknij podpowiedź, żeby wypełnić nią kolejny wiersz
5. Skorzystaj z **"Zaproponuj pierwszy wyraz"** jeśli nie wiesz od czego zacząć
6. Skorzystaj z **"Znajdź eliminator"** żeby znaleźć słowo, które najbardziej zawęzi pole kandydatów

---

## Funkcje

- Obsługa języka **polskiego** (słownik z odmianami — ~38 000 słów 5-literowych) i **angielskiego**
- Słowa od **4 do 11 liter** — przełączane jednym klikiem
- Podpowiedzi sortowane według **częstości liter** w pozostałych kandydatach — najlepsze słowa na górze
- **Eliminator** — znajduje słowo spoza puli kandydatów, które rozróżni ich jak najwięcej grup
- **Losowy pierwszy wyraz** — wybiera jeden z 30 najlepszych słów startowych, żeby nie być nudnym
- Kliknięcie podpowiedzi **automatycznie wypełnia** kolejny wiersz
- Działa **bez serwera** — otwórz `index.html` bezpośrednio w przeglądarce

---

## Jak postawić lokalnie

Nie potrzebujesz żadnego serwera ani instalacji. Wystarczy:

```bash
git clone https://github.com/Blackbetty312/wordle-resolver.git
cd wordle-resolver
```

Następnie otwórz `index.html` bezpośrednio w przeglądarce (dwuklik lub `File → Open`).

---

## Jak dodać nowy język

### 1. Przygotuj słownik

Potrzebujesz pliku tekstowego ze słowami — jeden z dwóch formatów:

- **Jedno słowo na linię** (jak `words_alpha_en.txt`)
- **Odmiany po przecinku** (jak `odm.txt` z [sjp.pl](https://sjp.pl/sl/odmiany/)) — skrypt wyekstrahuje wszystkie formy

### 2. Zaktualizuj `extract_words.py`

Dodaj sekcję analogiczną do polskiej lub angielskiej, np. dla języka niemieckiego:

```python
import re

GERMAN = re.compile(r'^[a-zäöüß]+$')
de_by_len = {n: set() for n in range(4, 12)}

with open('words_de.txt', encoding='utf-8') as f:
    for line in f:
        w = line.strip().lower()
        if GERMAN.match(w) and 4 <= len(w) <= 11:
            de_by_len[len(w)].add(w)

for n in range(4, 12):
    sorted_w = sorted(de_by_len[n])
    joined = ','.join(f'"{w}"' for w in sorted_w)
    with open(f'words{n}_de.js', 'w', encoding='utf-8') as f:
        f.write(f'WORDS_DE[{n}]=[{joined}];')
```

Uruchom skrypt:

```bash
python3 extract_words.py
```

### 3. Zaktualizuj `index.html`

W trzech miejscach:

**a) Zainicjuj zmienną globalną** (obok `WORDS_PL` i `WORDS_EN`):
```html
<script>var WORDS_PL = {}; var WORDS_EN = {}; var WORDS_DE = {};</script>
```

**b) Dodaj przycisk języka:**
```html
<button class="lang-btn" data-lang="de" onclick="setLang('de')">🇩🇪 Deutsch</button>
```

**c) Rozszerz `getLangStore()` i `wordFileName()`:**
```js
function getLangStore() {
  if (lang === 'pl') return WORDS_PL;
  if (lang === 'en') return WORDS_EN;
  if (lang === 'de') return WORDS_DE;
}

function wordFileName(n) {
  return `words${n}_${lang}.js`;
}
```

**d) Załaduj domyślny plik dla nowego języka** (opcjonalnie, jeśli chcesz go preładować):
```html
<script src="words5_de.js"></script>
```

### 4. Wrzuć na GitHub Pages

```bash
git add words*_de.js index.html extract_words.py
git commit -m "Add German language support"
git push
```

---

## Struktura plików

```
wordle-resolver/
├── index.html           # cała aplikacja (jeden plik)
├── extract_words.py     # skrypt generujący słowniki JS
├── words4_pl.js         # słowniki polskie (4–11 liter)
├── words5_pl.js
├── ...
├── words4_en.js         # słowniki angielskie (4–11 liter)
├── words5_en.js
└── ...
```

Słowniki są ładowane leniwie — `words5_pl.js` ładuje się przy starcie (domyślny widok), pozostałe dopiero gdy użytkownik wybierze daną długość lub język.

---

## Źródła słowników

| Język | Źródło |
|---|---|
| Polski | [sjp.pl/sl/odmiany](https://sjp.pl/sl/odmiany/) — lista słów z odmianami |
| Angielski | [dwyl/english-words](https://github.com/dwyl/english-words) — `words_alpha.txt` |

---

## Technologie

Czysty HTML + CSS + JavaScript. Zero zależności, zero frameworków, zero serwera.
