# 07 – IT Helpdesk'i veaotsingu protsess (Troubleshooting Process)

## 1. Eesmärk

Selle dokumendi eesmärk on kirjeldada struktureeritud töövoogu, mida IT-tugitöötaja kasutab kasutajate tehniliste probleemide tuvastamiseks, analüüsimiseks ja lahendamiseks.

Ühtne veaotsingu protsess aitab tagada, et probleemid lahendatakse süsteemselt, dokumenteeritult ja võimalikult tõhusalt.

## 2. Probleemist teavitamine (Incident Reporting)

IT-tugi saab kasutajalt teate tehnilise probleemi kohta.

Esmasel suhtlusel tuleb välja selgitada:
- Kes probleemist teavitab?
- Millist seadet või süsteemi probleem puudutab?
- Millal probleem tekkis?
- Milline veateade kuvatakse?
- Kas probleem takistab täielikult kasutaja tööd?
- Kas sama probleem esineb ka teistel kasutajatel?

Kõik olulised andmed tuleb dokumenteerida.

## 3. Probleemi prioriteedi määramine (Priority Assessment)

Probleemile määratakse prioriteet vastavalt selle mõjule ja kiireloomulisusele.

| Prioriteet | Kirjeldus | Näide |
|---|---|---|
| P1 – Kriitiline | Suur katkestus, mõjutab paljusid kasutajaid | Ettevõtte võrgukatkestus |
| P2 – Kõrge | Oluline tööfunktsioon ei tööta | Kasutajad ei pääse e-postile ligi |
| P3 – Keskmine | Piiratud mõju kasutaja tööle | Ühe kasutaja printeriprobleem |
| P4 – Madal | Väike mõju või üldine päring | Tarkvara kasutamise küsimus |

Prioriteedi määramisel tuleb arvestada nii probleemi mõju (Impact) kui ka kiireloomulisust (Urgency).

## 4. Esmane analüüs (Initial Diagnosis)

IT-tugitöötaja alustab probleemi analüüsimist.

Selle käigus:
- Kontrollitakse kasutajakonto olekut.
- Uuritakse võimalikke veateateid.
- Kontrollitakse võrguühendust.
- Vaadatakse üle seadme ja tarkvara seisukord.
- Selgitatakse välja, kas probleem on seotud ühe kasutaja või suurema süsteemiga.

Vajadusel kasutatakse Windowsi diagnostikatööriistu ja käsurea käske.

Näited:

```cmd
ipconfig /all
ping 8.8.8.8
nslookup google.com
```

## 5. Veaotsing ja lahenduse leidmine (Troubleshooting)

Probleemi lahendamisel tuleb liikuda lihtsamatest kontrollidest keerukamate toiminguteni.

Üldine töövoog:

1. Kontrolli füüsilisi ühendusi ja seadme olekut.
2. Kontrolli Windowsi ja rakenduste seadeid.
3. Uuri süsteemi veateateid ja logisid.
4. Kontrolli kasutajakontosid ja õigusi.
5. Kasuta vajadusel PowerShelli ja CMD diagnostikakäske.
6. Rakenda sobiv lahendus.
7. Kontrolli, kas probleem on kõrvaldatud.

Kui probleem ületab IT-tugitöötaja pädevuse või nõuab kõrgema taseme ligipääsu, tuleb see eskaleerida vastava valdkonna spetsialistile (Escalation).

## 6. Lahenduse kontrollimine (Verification)

Pärast lahenduse rakendamist tuleb veenduda, et probleem on kõrvaldatud.

Selleks:
- Testitakse probleemset funktsiooni uuesti.
- Kontrollitakse, kas veateade on kadunud.
- Veendutakse, et kasutaja saab oma tööülesandeid jätkata.
- Vajadusel küsitakse kasutajalt tagasisidet.

Probleemi ei tohiks lugeda lahendatuks enne, kui lahendus on kontrollitud.

## 7. Dokumenteerimine (Documentation)

Iga juhtumi kohta tuleb säilitada oluline teave:

- Juhtumi number (Ticket ID).
- Kasutaja ja seadme andmed.
- Probleemi kirjeldus.
- Tehtud kontrollid ja veaotsingu sammud.
- Tuvastatud algpõhjus.
- Rakendatud lahendus.
- Lahendamise kuupäev ja tulemus.

Dokumentatsioon aitab lahendada korduvaid probleeme kiiremini ning jagada teadmisi IT-meeskonna liikmete vahel.

## 8. Juhtumi sulgemine (Incident Closure)

Kui lahendus on kontrollitud ja kasutaja on probleemist teavitatud, saab juhtumi sulgeda.

Enne sulgemist tuleb veenduda, et:
- Probleem on lahendatud.
- Vajalik dokumentatsioon on olemas.
- Kasutajale on lahendusest teada antud.
- Vajadusel on lisatud ennetavad soovitused.

## 9. Turvalisus ja head praktikad (Security & Best Practices)

IT-tugitöötaja peab järgima organisatsiooni turvanõudeid.

Olulised põhimõtted:
- Ära küsi ega salvesta kasutajate paroole.
- Kasuta ainult vajalikke ligipääsuõigusi.
- Ära muuda süsteemi seadeid ilma mõju hindamata.
- Kaitse kasutajate isikuandmeid.
- Dokumenteeri olulised muudatused.
- Eskaleeri kahtlased turvaintsidendid vastavalt organisatsiooni korrale.

## 10. Kokkuvõte (Conclusion)

Struktureeritud IT Helpdesk'i protsess aitab lahendada tehnilisi probleeme järjepidevalt ja professionaalselt.

Selle projekti käigus käsitletud juhtumid näitavad, kuidas tuvastada Windowsi, võrgu, printeri, Outlooki ja kasutajaõigustega seotud probleeme.

Projekt demonstreerib algtaseme IT-tugitöötaja teadmisi veaotsingust, Windowsi haldusest, tehnilisest dokumenteerimisest ja kasutajatoe põhimõtetest.

**Projekti tüüp:** iseseisev praktiline simulatsioon ja tehniline dokumentatsioon. Tegemist ei ole ettevõtte tootmiskeskkonnas tehtud IT-tööga.