# Silverguiden

Silverguiden är ett terminalprogram i Python för dig som vill veta mer om gamla svenska mynt. Du kan räkna om mellan myntenheter, se hur mycket silver ett mynt innehåller och räkna ut vad det är värt med dagens silverpris.

## Vad du kan göra

Programmet startar med en meny där du väljer med en siffra:

```
=== Silverguiden ===
1. Räkna om mynt
2. Beräkna silvervikt
3. Beräkna samlarvärde
4. Avsluta
```

### 1. Räkna om mynt

Räknar om mellan myntenheter i två myntordningar:

- **1525 års myntordning:** penning, fyrk, örtug, öre, ferding, mark och daler
- **1790 års myntordning:** skilling, öre och daler/riksdaler

Omräkningen bygger på dessa förhållanden:

| Enhet | Värde |
|-------|-------|
| 1 daler | 4 mark, 16 ferding, 32 öre, 96 örtugar, 128 fyrkar eller 768 penningar |
| 1 daler / riksdaler (1790) | 48 skilling eller 32 öre |
| 1 skilling | 16 penningar |

Svaren räknas exakt, så ett resultat kan bli ett bråk, till exempel 1 skilling = 2/3 öre.

### 2. Beräkna silvervikt

Räknar ut hur många gram silver ett eller flera mynt innehåller.

1. Välj valör genom att ange dess nummer i listan (penning, fyrk, örtug, öre, ferding, mark, daler, riksdaler eller skilling).
2. Ange hur många mynt du har.
3. Svara `j` om du vill lägga till fler mynt, annars `n`.
4. Programmet visar den totala silvervikten i gram.

Utgångspunkten är att 1 daler eller riksdaler innehåller 24,83 g silver. Övriga valörer räknas som en andel av en daler, så 1 daler ger 24,830 g och 1 skilling ger 0,517 g.

### 3. Beräkna samlarvärde

Räknar ut ett myntsamlings värde. Varje mynts värde består av två delar:

- **Silvervärdet:** silvervikten multiplicerad med dagens silverpris per gram
- **Ålderstillägg:** 10 kr för varje år sedan myntet präglades

Du anger valör och präglingsår för varje mynt, och programmet visar det sammanlagda värdet i kronor. Ett präglingsår i framtiden godkänns inte.

### 4. Avsluta

Stänger programmet.

## Dagens silverpris

Silverpriset (kr per gram) hämtas automatiskt från [libertysilver.se](https://www.libertysilver.se/). Det sker genom **web scraping** av sidans innehåll, inte via något API. Därför behöver programmet internetanslutning för att få ett aktuellt pris.

Varje hämtat pris sparas tillsammans med datum och tid i filen `silver_price_cache.json`. Om webbplatsen inte går att nå används det senast sparade priset, och programmet visar en varning om vilken tidpunkt priset kommer från.

## Installation och start

**Krav:** Python 3.10 eller senare. Programmet är testat på Python 3.10 till 3.14.

```bash
git clone <repo-url>
cd agilametoder
pip install requests
python main.py
```

Paketet `requests` används för att hämta silverpriset.

## Köra testerna

```bash
pip install pytest
python -m pytest
```

Ett av testerna hämtar priset från libertysilver.se på riktigt och kräver därför internetanslutning.
