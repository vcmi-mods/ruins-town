# Ruins Legacy Collection — 2.0.38 RC3

Kandydat do wydania dla VCMI 1.8. Nie jest to jeszcze zatwierdzone wydanie publiczne.

## Instalacja i wybór edycji

1. Zrób kopię dotychczasowego katalogu `ruins-town` i zapisów gry. Wyłącz samodzielne `ruins-092` i `ruins-town-var`.
2. Usuń poprzednią kopię moda z aktywnego katalogu Mods (zachowaj backup poza nim). Rozpakuj archiwum tak, aby w katalogu Mods znalazł się `ruins-town/mod.json`. Nie nakładaj plików na starą instalację: część nazw zasobów uległa zmianie, a zbędne submody Stack Experience usunięto.
3. W launcherze VCMI włącz Ruins. Bez dodatkowych ustawień otrzymasz Modern. Opcjonalnie włącz jedną edycję historyczną. Nie włączaj kilku naraz.
4. Zdecyduj o submodach przed rozpoczęciem nowej rozgrywki. Nie zmieniaj edycji, doświadczenia ani zestawu kompatybilności w trakcie kampanii lub mapy. Zapisy starych samodzielnych modów nie mają gwarancji zgodności.

| Edycja | Źródło | Wybór |
|---|---|---|
| Modern | 2.0.37 | Domyślnie, bez submoda historycznego |
| Original | 0.92.2 | Original 0.92 |
| Classic | 1.2.5 | Classic 1.2.5 |
| Variation | 1.0.1 | Variation 1.0.1 |

Legacy View jest dodatkiem do Modern: przywraca historyczny ekran miasta i część grafik mapy, a także historycznego dowódcę Veteran Tracker dla obu klas. Nie jest piątą niezależną edycją. Monument oraz Jail pozostają oddzielnymi budynkami w Modern i Legacy View.

## Opcjonalne mechaniki i HotA

- Stack Experience: wbudowane, osobne tabele Modern i Variation; dodatkowy submod Ruin nie jest potrzebny. Wymagany jest aktywny moduł doświadczenia oddziałów w VCMI. Original i Classic nie mają własnych tabel. Nie zmieniaj go w istniejącym zapisie.
- Additional bonuses icons: niezależna opcja graficzna dla wszystkich edycji. Ukryte łączniki nakładają pasujące ikony; Modern i Variation zachowują dotychczasową ikonę SE.
- HotA nie jest wymagane. Łączniki potrzebują właściwych submodów HotA; zgodne łączniki mogą zostać automatycznie aktywowane przez silnik. Sprawdź aktywny preset w launcherze.
- Interference zmienia Wodena z Resistance na Interference; Game Balance – Heroes zmienia wybrane specjalizacje jednostek Modern i Variation. Opis Myry o premii HP dotyczy aktywnego HotA First Aid i rzeczywistego namiotu.
- Highlands: łącznik Modern pozwala ulepszyć posiadaną umiejętność Evasion w Hermit's Shack z Basic na Advanced lub z Advanced na Expert. Nie daje jej od zera.

## Wybrane zasady Modern

- Guerilla: sześć min na stronę bitwy, nie sześć na każdy oddział. Huntsman na R10 ma odporność na wyzwolenie miny przy aktywnych tabelach SE.
- Odporność na obrażenia zaklęć nie oznacza immunitetu na efekty zaklęć. Orb of Vulnerability nie usuwa redukcji obrażeń magicznych.
- Monument: 500 zł i 5 rudy, wymaga Town Hall; +1 Knowledge raz na bohatera w danym Monumencie.
- Jail: +1 Defense dla bohatera stacjonującego w mieście; blokuje odwrót i kapitulację atakującego, gdy miasta broni bohater. Przy obronie samą załogą silnik pozwala atakującemu uciec.
- Wickerman: +5000 zł dziennie, +50% przyrostu; +20% HP jednostek Ruin należących do drużyny, Expert Sacrifice dla bohaterów Ruin tej drużyny. Variation zachowuje odmienną premię +25% HP i zasięg właściciela.

Opisy zdolności poszczególnych edycji znajdują się w Wikipedii jednostek w grze. Nie zakładaj, że jednostki o identycznych nazwach mają identyczne mechaniki w różnych edycjach.

## Odbiór bazowego RC1 i stan RC3

RC2 integruje Stack Experience; RC3 uniezależnia Additional bonuses icons i ogranicza zwykłe patche do ikon. Regresja RC2/RC3 w silniku pozostaje do wykonania. Testy headless RC1 przeszły na VCMI 1.8.0.964577d (pin `964577d2965ee50ed26e06db5bb209c670377d3d`). HotA sprawdzono na konfiguracji z 7 grudnia 2026 r. Właściwe zasoby komercyjnej gry bazowej i klient graficzny nie były dostępne w środowisku testowym. Wymagany odbiór w kliencie: `VISUAL_QA.md`. Przy zgłoszeniu dołącz wersję VCMI, aktywne mody, edycję, log i kroki reprodukcji.

Autorzy: zgodnie z zachowanymi manifestami źródłowymi i opisami. Zachowano pierwotny README z instrukcją udziału w projekcie. Zasoby podstawowej gry H3 nie są dołączone.
