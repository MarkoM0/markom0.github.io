# 01 — POS-süsteemi paigaldamise kontrollnimekiri

## Olukorra kirjeldus

Väike jaemüügikauplus vajab ühte kassasüsteemiga tööjaama. Kavandatav lahendus sisaldab järgmisi seadmeid:

- Windowsi tööjaam
- POS-tarkvara (demo- või õppekeskkond)
- Kviitungiprinter
- Vöötkoodiskanner
- Makseterminal (ainult ühenduse kontrollimiseks, mitte päris maksete tegemiseks)
- Võrguühendus

See kontrollnimekiri on planeerimise ja kontrollimise abivahend, mitte konkreetse tootja paigaldusjuhend.

## A. Ettevalmistus enne paigaldamist

| Kontroll | Oodatav tulemus | Staatus / märkused |
|---|---|---|
| Kliendi või tegevuskoha kontaktandmete kinnitamine | Kontaktisik ja paigaldusaeg on fikseeritud | Kontrollimata |
| Tööjaama vastavuse kontrollimine | Seadme nõuded on võrreldud tootja dokumentatsiooniga | Kontrollimata |
| Windowsi uuenduste ja taaskäivituse kontroll | Paigaldamist ei sega ootel taaskäivitus | Kontrollimata |
| Administraatoriõiguste kinnitamine | Vajalik kasutajakonto või kinnitatud paigaldusprotsess on olemas | Kontrollimata |
| POS-litsentsi ja paigaldusfaili kontroll | Kasutatakse ametlikku tootja allikat ja kehtivat litsentsi | Kontrollimata |
| Võrguühenduse kontroll | Olemas on lubatud kaabel- või Wi-Fi-ühendus | Kontrollimata |
| Seadmete ja kaablite kontroll | Vajalikud seadmed, toiteadapterid ja kaablid on olemas | Kontrollimata |
| Varundamise ja taastamise plaani kontroll | Olemasolevad andmed ja seaded on vajadusel kaitstud | Kontrollimata |

## B. Paigaldamise tööjärjekord

1. Märgi üles tööjaama tootja, mudel, Windowsi versioon ja arvuti nimi.
2. Kontrolli võrguühendust ning kuupäeva ja kellaaja seadeid.
3. Paigalda POS-tarkvara tootja kinnitatud allikast.
4. Rakenda tootja dokumentatsioonis kirjeldatud seadistused.
5. Lisa fiktiivsed testtooted ja õppekeskkonnale sobivad maksuseaded.
6. Paigalda kviitungiprinteri draiver printeri tootja ametlikust allikast.
7. Ühenda ja seadista vöötkoodiskanner vastavalt seadme kasutusjuhendile.
8. Kontrolli makseterminali lubatud ühendusviisi teenusepakkuja dokumentatsiooni alusel. Ära tee päris maksetehingut.
9. Tee kontrollid failis `07-test-plan-and-results.md` kirjeldatud testplaani järgi.
10. Selgita kliendile süsteemi põhikasutust ja probleemi korral abi saamise võimalusi.

## C. Süsteemi üleandmise kontrollnimekiri

- [ ] POS-tarkvara käivitub probleemideta.
- [ ] Testtooted on süsteemis nähtavad.
- [ ] Testostu summad arvutatakse õigesti.
- [ ] Kviitungi väljastamine on kontrollitud või riistvara puudumine on dokumenteeritud.
- [ ] Skanneri sisestus on kontrollitud või simulatsioon on dokumenteeritud.
- [ ] Võrgukontrollide tulemused on kirja pandud.
- [ ] Klient teab, kuidas tehnilisest probleemist teada anda.
- [ ] Kõik lahendamata probleemid on dokumenteeritud koos vastutaja ja järgmise tegevusega.
- [ ] Süsteemi üleandmine on dokumenteeritud.

## D. Paigalduse dokumenteerimine

| Väli | Andmed |
|---|---|
| Tegevuskoht / klient | Fiktiivne õppekeskkond |
| Kuupäev | Lisa kuupäev, millal labori läbi teed |
| Tööjaam | Lisa enda õppearvuti tegelikud andmed |
| POS-tarkvara | Lisa demo tarkvara nimi ja versioon, kui kasutad |
| Printer | Lisa mudel või märgi „simuleeritud“ |
| Skanner | Lisa mudel või märgi „simuleeritud“ |
| Makseterminal | Ühendamise töövoog dokumenteeritud; päris maksetesti ei tehtud |
| Tulemus | Täida pärast testimist |
| Lahendamata probleemid | Täida pärast testimist |

## E. Millal võib töö lugeda lõpetatuks?

Ära märgi kontrolli edukaks ainult selle põhjal, et lugesid juhendi läbi.

Märgi kontroll **„Läbitud“** ainult siis, kui oled vastava toimingu päriselt teinud ja tulemust kontrollinud.
