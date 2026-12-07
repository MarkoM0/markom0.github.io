# POS-süsteemide paigaldamise ja tehnilise tugi!

**Projekti tüüp:** Iseseisev praktiline projekt  
**Fookus:** POS-süsteemide seadistamine, välisseadmed, Windowsi tööjaama tugi, võrgudiagnostika, probleemide lahendamine ja kliendisuhtlus.

## Projekti eesmärk

Selle projekti eesmärk on näidata tehnilise toe konsultandi tööprotsessi, mis hõlmab müügikohasüsteemi (POS) tööjaama ettevalmistamist, tavapäraste välisseadmete ühendamist, põhikontrollide tegemist ja tehniliste probleemide dokumenteerimist.

Projekt on loodud praktiliste tõrkeotsinguoskuste ja süsteemse dokumenteerimise demonstreerimiseks.

## Projekti sisu

    1. Windowsi tööjaama ettevalmistamine POS-süsteemi paigaldamiseks.
    2. Näidistoodete kataloogi koostamine ja fiktiivse POS-keskkonna seadistamine.
    3. Kviitungiprinteri ja vöötkoodiskanneri seadistamise dokumenteerimine.
    4. Tööjaama ja võrgu ohutu, ainult andmeid lugeva diagnostika läbiviimine.
    5. Kümne simuleeritud tehnilise probleemi lahendamine.
    6. Kliendile mõeldud selgete juhendite ja probleemijuhtumite dokumenteerimine.

## Projekti kaustastruktuur

POS-Systems-Installation-Technical-Support-Lab/
├── README.md
├── docs/
│   ├── 01-installation-checklist.md
│   ├── 02-pos-configuration.md
│   ├── 03-hardware-setup.md
│   ├── 04-network-diagnostics.md
│   ├── 05-troubleshooting-cases.md
│   ├── 06-customer-support-guide.md
│   └── 07-test-plan-and-results.md
├── scripts/
│   └── pos-workstation-diagnostics.ps1
├── data/
│   ├── sample-products.csv
│   └── sample-incidents.csv
└── evidence/
    └── ADD-YOUR-SCREENSHOTS-HERE.md
```

## Kuidas projekti käsitleda?

### 1. etapp — Paigalduse planeerimine

- Loe läbi fail `docs/01-installation-checklist.md`.
- Tutvu näidistoodete kataloogiga failis `data/sample-products.csv`.
- Täida seadistamise andmed failis `docs/07-test-plan-and-results.md`.

### 2. etapp — POS-keskkonna seadistamine

- Järgi juhiseid failis `docs/02-pos-configuration.md`.
- Kasuta näidistooteid ja hindu ainult testandmetena.
- Kontrolli arvutuste õigsust testplaanis toodud näidisjuhtumite abil.

### 3. etapp — Välisseadmete ühendamine ja kontrollimine

- Järgi juhiseid failis `docs/03-hardware-setup.md`.
- Kasuta päris kviitungiprinterit või vöötkoodiskannerit ainult juhul, kui sul on vastav seade olemas.
- Kui sul puudub vajalik riistvara, dokumenteeri eeldatavad kontrolltoimingud simulatsioonina. Ära väida, et füüsiline test on tehtud, kui seda tegelikult ei toimunud.

### 4. etapp — Tööjaama diagnostika

Ava PowerShell. Kui skriptide käivitamine on piiratud, kasuta allolevaid käske. See muudab käivituspoliitikat ainult praeguse PowerShelli protsessi ajaks ega muuda süsteemi üldisi turvaseadeid.

    powershell:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\scripts\pos-workstation-diagnostics.ps1


Skript teostab ainult andmeid lugevaid kontrolle ja salvestab tekstilise diagnostikaaruande skriptiga samas asukohas olevasse `Reports` kausta.

Enne aruande avaldamist vaata selle sisu üle ja eemalda isiklikud või tundlikud andmed.

### 5. etapp — Tehniliste probleemide lahendamine

- Lahenda kümme näidisjuhtumit failis `docs/05-troubleshooting-cases.md`.
- Dokumenteeri probleemide sümptomid, tehtud kontrollid, algpõhjus, lahendus ja tulemuse kontrollimine.
- Kasuta jälgimise näidisena faili `data/sample-incidents.csv`.

### 6. etapp — Kliendisuhtlus

- Kasuta faili `docs/06-customer-support-guide.md`, et harjutada tehniliste toimingute selgitamist kliendile arusaadavas keeles.
- Koosta iga probleemijuhtumi kohta lühike lahenduse kokkuvõte.

## Ohutus ja projekti piirangud

- Kasuta ainult fiktiivseid tooteid, kliente ja tehinguid.
- Ära sisesta projekti päris pangakaardiandmeid, PIN-koode, paroole ega makseteenuse kasutajatunnuseid.
- Ära ühenda ega testi päris maksete töötlemise süsteeme.
- Ära muuda selle harjutuse käigus tulemüüri reegleid, ruuteri seadeid ega töökeskkonnas kasutatava POS-süsteemi seadistusi.
- Diagnostikas kasutatav skript kogub põhilist kohalikku süsteemiteavet. Vaata aruanne enne jagamist üle ja eemalda tundlikud andmed.
- Päris seadmetega töötamisel järgi alati seadme ja tarkvara tootja ametlikke juhiseid.

## Tõendusmaterjal, mis tuleb enne avaldamist lisada

Lisa kausta `evidence/` enda tehtud ekraanipildid, näiteks:

- Täidetud näidistoodete kataloog.
- Testtehingu tulemus demokeskkonnas (ilma päris makseta).
- Windowsi printeriseaded või printeri testleht, kui sul on vastav printer olemas.
- Tundlikest andmetest puhastatud diagnostikaaruanne.
- Täidetud tehnilise probleemi lahendamise näide.

Lisa ainult selliseid ekraanipilte, mis kajastavad sinu enda tehtud tööd.

## Demonstreeritavad oskused

- Windowsi tööjaamade probleemide diagnostika ja tõrkeotsing.
- TCP/IP ja DNS-i põhikontrollid.
- POS-süsteemide paigalduse planeerimine.
- Välisseadmete ühendamise ja seadistamise põhimõtted.
- Tehniliste probleemide süsteemne käsitlemine ja dokumenteerimine.
- Kliendisuhtlus ja kasutajate juhendamine.
- Tehnilise dokumentatsiooni koostamine.

## Oluline märkus

Tegemist on iseseisva projektiga, mis kasutab fiktiivseid andmeid ja probleemijuhtumeid.