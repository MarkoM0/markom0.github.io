# POS-süsteemi testimisplaan ja tulemused

## Eesmärk

Selle dokumendi eesmärk on kirjeldada POS-süsteemi põhifunktsioonide, seadmete ja võrguühenduse testimist.

Testimise käigus dokumenteeritakse tulemused ja tuvastatud probleemid.

## 1. Testkeskkond

Täida enne testimist järgmised andmed:

| Väli | Kirjeldus |
|---|---|
| Kuupäev | Testimise kuupäev |
| Windowsi versioon | Kasutatava operatsioonisüsteemi versioon |
| POS-süsteem | Demo- või testkeskkonna nimi |
| Printer | Kasutatud printeri mudel või simulatsioon |
| Skanner | Kasutatud skanneri mudel või simulatsioon |
| Makseterminal | Seadme mudel või simulatsioon |
| Võrguühendus | Ethernet või Wi-Fi |

**Märkus:** makseterminaliga ei tehta päris makseid.

## 2. Testjuhtumid

| ID | Test | Oodatav tulemus | Tulemus |
|---|---|---|---|
| T01 | POS-demo käivitamine | Rakendus avaneb veateateta | Täita |
| T02 | Testtoote otsimine | Toode leitakse kataloogist | Täita |
| T03 | Kahe paari töökinnaste lisamine ostukorvi | Reasumma on 17,00 € | Täita |
| T04 | LED-töölambi lisamine ostukorvi | Reasumma on 24,90 € | Täita |
| T05 | Vahesumma kontrollimine | Vahesumma on 41,90 € | Täita |
| T06 | Näitliku 20% maksu arvutamine | Maksusumma on 8,38 € | Täita |
| T07 | Lõppsumma kontrollimine | Lõppsumma on 50,28 € | Täita |
| T08 | Printeri tuvastamine Windowsis | Printer tuvastatakse või simulatsioon dokumenteeritakse | Täita |
| T09 | Vöötkoodi sisestamine | Kood ilmub Notepadi või simulatsioon dokumenteeritakse | Täita |
| T10 | Diagnostikas skripti käivitamine | Raport luuakse veateateta | Täita |
| T11 | Probleemilahenduse näite läbimine | Kontrollid ja lahendus dokumenteeritakse | Täita |
| T12 | Lahenduse selgitamine kasutajale | Kasutaja saab selgetest juhistest aru | Täita |

**Märkus:** 20% maksumäär on siin ainult arvutamise näide, mitte juhis tegeliku müügikeskkonna maksuseadistuste kohta.

## 3. Testimise tulemuste tähendused

Kasuta tulemuste dokumenteerimisel järgmisi tähiseid:

| Staatus | Tähendus |
|---|---|
| Läbitud | Test tehti ja oodatud tulemus saavutati |
| Ebaõnnestunud | Test tehti, kuid oodatud tulemust ei saavutatud |
| Simuleeritud | Tegelikku seadet või tarkvara polnud, kuid töövoog dokumenteeriti |
| Testimata | Testi ei ole veel tehtud |

Ära märgi testi läbituks, kui seda pole tegelikult tehtud.

## 4. Eneseanalüüs

Pärast testimist vasta järgmistele küsimustele:

1. Milline test oli kõige keerulisem ja miks?
2. Millise probleemi algpõhjuse tuvastamine oli kõige huvitavam?
3. Mida õppisid POS-seadmete ja välisseadmete ühendamise kohta?
4. Millise probleemi peaks edastama POS-süsteemi teenusepakkujale?
5. Mida muudaksid paigaldamise kontrollnimekirjas?

## 5. Kokkuvõte

Testimise eesmärk on veenduda, et POS-süsteem ja sellega ühendatud seadmed töötavad ootuspäraselt.

Oluline on teha teste süstemaatiliselt, dokumenteerida tulemused ja eristada tegelikult kontrollitud tulemusi simuleeritud tegevustest.

See projekt annab praktilise ülevaate POS-süsteemide paigaldamisest, seadistamisest, diagnostikast ja tehnilisest toest.