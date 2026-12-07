# POS-süsteemi probleemide lahendamise näited

## Eesmärk

Selles dokumendis on kümme simuleeritud probleemi, mis aitavad harjutada POS-süsteemide tehnilist tuge ja rikete tuvastamist.

Need näited on loodud käesoleva projekti jaoks ega kujuta endast päris klientide teenindamise kogemust.

## Juhtum 1: Kviitungiprinterit ei kuvata Windowsis

**Probleem:** POS-süsteem ei leia kviitungiprinterit.

**Kontrollimine:**
- Kontrolli printeri toidet ja olekut.
- Kontrolli USB- või võrgukaablit.
- Ava Windowsi printerite nimekiri.
- Kontrolli seadmehaldurist, kas seade on tuvastatud.
- Kontrolli tootja draiveri olemasolu.

**Võimalik põhjus:** ühenduse probleem või puuduv draiver.

**Lahendus:** taasta ühendus ja vajadusel paigalda tootja juhiste järgi sobiv draiver.

**Kontroll:** veendu, et printer on tuvastatud ja testleht prinditakse edukalt.

## Juhtum 2: Printimisjärjekord on kinni jäänud

**Probleem:** kviitungi printimistöö jääb järjekorda.

**Kontrollimine:**
- Kontrolli printeri olekut.
- Veendu, et paber on olemas ja kaas suletud.
- Ava Windowsi printimisjärjekord.
- Kontrolli Print Spooler teenuse olekut.

**Võimalik põhjus:** printer on võrguühenduseta, paber on otsas või printimisjärjekord on blokeeritud.

**Lahendus:** kõrvalda printeri veateade. Vajadusel tühjenda testtöö või taaskäivita printimisteenus vastavalt lubatud juhistele.

**Kontroll:** prindi uus testleht.

## Juhtum 3: Vöötkoodiskanner ei sisesta teksti

**Probleem:** skannimisel ei ilmu teksti.

**Kontrollimine:**
- Ava Notepad.
- Kontrolli USB-kaablit ja ühendust.
- Proovi teist USB-porti.
- Vaata üle seadme kasutusjuhend ja töörežiim.

**Võimalik põhjus:** ühenduse probleem, vale töörežiim või seadme rike.

**Lahendus:** taasta ühendus ja kontrolli skanneri seadistust tootja juhiste järgi.

**Kontroll:** skanni test-vöötkood ja veendu, et kood ilmub Notepadi.

## Juhtum 4: POS-tööjaamal puudub võrguühendus

**Probleem:** POS-teenus ei ole kättesaadav.

**Kontrollimine:**
- Kontrolli võrgukaablit või Wi-Fi ühendust.
- Käivita `ipconfig /all`.
- Kontrolli IP-aadressi, vaikelüüsi ja DNS-servereid.

**Võimalik põhjus:** katkine ühendus, Wi-Fi katkestus või DHCP probleem.

**Lahendus:** taasta lubatud võrguühendus. DHCP probleemide korral pöördu võrguadministraatori poole.

**Kontroll:** veendu, et tööjaamal on oodatud võrguseaded ja vajalikud teenused on kättesaadavad.

## Juhtum 5: POS-serveri nime ei leita

**Probleem:** POS-süsteem ei suuda serveriga ühendust luua.

**Kontrollimine:**
- Käivita `nslookup`.
- Kontrolli teenusepakkuja juhiseid.
- Kontrolli, kas teenusepakkuja teenus töötab.

**Võimalik põhjus:** DNS-i või teenuse kättesaadavuse probleem.

**Lahendus:** dokumenteeri tulemus ja edasta DNS-i probleem võrguadministraatorile või POS-süsteemi tehnilisele toele.

**Kontroll:** veendu, et serveri nimi lahendatakse õigesti ja ühendus töötab.

## Juhtum 6: POS-rakendus ei käivitu

**Probleem:** rakendus sulgub käivitamisel või kuvab veateate.

**Kontrollimine:**
- Pane kirja täpne veateade.
- Taaskäivita tööjaam.
- Kontrolli rakenduse versiooni ja süsteeminõudeid.
- Uuri, kas sama probleem esineb ka teistel kasutajatel.

**Võimalik põhjus:** ebaõnnestunud uuendus, kahjustatud rakendus või vajaliku teenuse probleem.

**Lahendus:** järgi teenusepakkuja parandamise või uuesti paigaldamise juhiseid. Ära kustuta rakenduse andmeid ilma varukoopia ja loata.

**Kontroll:** veendu, et rakendus avaneb ja testkasutaja saab demo-keskkonda sisse logida.

## Juhtum 7: Vöötkoodi ei leita POS-süsteemist

**Probleem:** skanner sisestab koodi, kuid POS-süsteem ei leia toodet.

**Kontrollimine:**
- Võrdle skannitud koodi tooteandmetes oleva koodiga.
- Kontrolli algusnulle ja tühikuid.
- Kontrolli võimalikke duplikaate.

**Võimalik põhjus:** vale või puuduv vöötkood tooteandmetes.

**Lahendus:** paranda testtoote andmed.

**Kontroll:** skanni kood uuesti ja veendu, et kuvatakse õige toode.

## Juhtum 8: Ostukorvi summa on vale

**Probleem:** POS-süsteemi arvutatud summa erineb oodatud summast.

**Kontrollimine:**
- Kontrolli toodete koguseid.
- Kontrolli ühikuhindu.
- Kontrolli allahindlusi.
- Kontrolli maksu ja ümardamist.

**Võimalik põhjus:** vale tootehind, testmaksu seadistus või arvutuslik erinevus.

**Lahendus:** paranda testkeskkonna seadistus.

**Kontroll:** arvuta summa uuesti ja võrdle oodatud tulemusega. Päris müügikeskkonna maksuseadistused tuleb alati üle kontrollida vastutava isikuga.

## Juhtum 9: Makseterminal on ühendusest väljas

**Probleem:** POS-süsteem teatab, et makseterminal pole kättesaadav.

**Kontrollimine:**
- Pane kirja terminali mudel ja veateade.
- Kontrolli toidet.
- Kontrolli ühendust teenusepakkuja juhiste järgi.
- Kontrolli makseteenuse pakkuja teenuse olekut.

**Võimalik põhjus:** ühenduse katkestus, sidumise probleem või teenusepakkuja tõrge.

**Lahendus:** järgi teenusepakkuja juhiseid ja vajadusel edasta probleem tema tehnilisele toele.

**Kontroll:** veendu, et terminali olek on „ühendatud“ või „valmis“. Ära tee päris makset.

## Juhtum 10: Kasutaja ei saa müüki lõpetada

**Probleem:** kasutaja ei oska POS-süsteemis müüki lõpuni viia.

**Kontrollimine:**
- Küsi, millises etapis probleem tekib.
- Proovi probleemi demo-keskkonnas korrata.
- Selgita välja, kas tegemist on kasutusoskuse või tehnilise rikkega.

**Võimalik põhjus:** kasutaja ei tunne töövoogu või juhised pole piisavalt selged.

**Lahendus:** juhenda kasutajat samm-sammult ja vajadusel koosta lühike kasutusjuhend.

**Kontroll:** kasutaja suudab demo-müügi iseseisvalt lõpuni viia.

## Probleemiteate dokumenteerimise vorm

Iga probleemi kohta tuleks dokumenteerida:

| Väli | Kirjeldus |
|---|---|
| Pöördumise ID | Unikaalne pöördumise number |
| Kuupäev | Probleemi registreerimise kuupäev |
| Kasutaja kirjeldus | Millest kasutaja teatas |
| Mõju tööle | Kui palju probleemi töö mõjutab |
| Kontrollitud sammud | Milliseid kontrolle tehti |
| Tulemused | Mida kontrollimisel leiti |
| Probleemi põhjus | Kinnitatud või oletatav põhjus |
| Lahendus | Milliseid samme probleemi lahendamiseks kasutati |
| Kontroll | Kuidas veenduti, et probleem on lahendatud |
| Edasine tegevus | Kas probleem vajab eskaleerimist või järelkontrolli |
| Staatus | Avatud, lahendamisel või lahendatud |

## Kokkuvõte

Probleemide lahendamisel on oluline töötada süstemaatiliselt, dokumenteerida tehtud kontrollid ja veenduda, et lahendus toimib.

Kui probleemi ei ole võimalik oma pädevuse piires lahendada, tuleb see edastada vastavale tehnilisele toele.