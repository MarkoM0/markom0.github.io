# 02 — POS-süsteemi seadistamise näidisülesanne

## Olukorra kirjeldus

Seadista fiktiivse väikese kaupluse **Northfield Farm Supplies** POS-keskkond, kasutades demokeskkonda või dokumenteeritud arvutustabeli simulatsiooni.

Kõik projektis kasutatavad tooted, hinnad ja maksunäited on fiktiivsed õppeandmed. Enne päris süsteemi kasutuselevõttu tuleb maksuseaded alati üle kontrollida kehtivate õigusaktide ja POS-tarkvara tootja juhiste alusel.

## 1. Toodete kataloog

Impordi või sisesta käsitsi andmed failist `data/sample-products.csv`.

Kontrolli järgmist:

- Igal tootel on kordumatu tootekood (SKU).
- Toodete nimetused on selged ja ühtse kirjapildiga.
- Hinnad on numbrilised ja esitatud kahe komakohaga.
- Vöötkoodid on kordumatud, kui need on toodetele määratud.
- Mitteaktiivseks märgitud tooteid ei saa teststsenaariumi käigus müüa.

## 2. Näidiskorvi summa arvutamine

Kasuta järgmisi fiktiivseid testandmeid:

| Toode | Kogus | Ühiku hind | Rea summa |
|---|---:|---:|---:|
| Töökindad | 2 | 8,50 € | 17,00 € |
| LED-töötuli | 1 | 24,90 € | 24,90 € |
| **Vahesumma** | | | **41,90 €** |

Selles harjutuses kasuta arvutuste kontrollimiseks näitlikku 20% maksumäära:

- Maksusumma: 41,90 € × 0,20 = 8,38 €
- Summa koos näitliku maksuga: 50,28 €

Tegemist on matemaatilise testnäitega, mitte maksunõustamise ega väitega, et selline maksumäär kehtib päris ettevõtte puhul.

## 3. Seadistuste kontrollimine

| Seadistus | Õppekeskkonna ootus | Tulemus |
|---|---|---|
| Kaupluse nimi | Northfield Farm Supplies | Märgi tulemus |
| Valuuta | EUR | Märgi tulemus |
| Toodete kataloog | Näidis-CSV sisestatud | Märgi tulemus |
| Tootekoodide kordumatus | Korduvad koodid puuduvad | Märgi tulemus |
| Hinnavorming | Kaks komakohta | Märgi tulemus |
| Maksuseadistus | Selgelt näitlikuks märgitud maksumäär | Märgi tulemus |
| Kviitungi päis | Fiktiivse kaupluse nimi | Märgi tulemus |
| Testtehing | Kasutatakse ainult demo- või testrežiimi | Märgi tulemus |

## 4. Testtehingu tegemise töövoog

1. Ava POS-demokeskkond või arvutustabeli simulatsioon.
2. Otsi toodet „Töökindad“ (Work gloves).
3. Määra koguseks 2.
4. Lisa ostukorvi toode „LED-töötuli“ (LED work light).
5. Kontrolli, et vahesumma oleks 41,90 €.
6. Rakenda näitlik 20% maksumäär.
7. Kontrolli, et lõppsumma oleks 50,28 €.
8. Salvesta või jäädvusta testimise tulemus ilma päris kliendi- või makseandmeid kasutamata.

## 5. Mida tuleb dokumenteerida?

Pane kirja:

 - Millist demo-rakendust või simulatsiooni kasutasid.
 - Millised tooteandmed süsteemi sisestasid.
 - Milliste arvutuste õigsust kontrollisid.
 - Milliseid seadistusprobleeme tuvastasid.
 - Kas tegemist oli päris tarkvaratestiga või arvutustabeli simulatsiooniga.