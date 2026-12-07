# POS-tööjaama võrguühenduse diagnostika

## Eesmärk

Selle projekti eesmärk on kontrollida, kas POS-tööjaama võrguühendus ja põhilised võrguseaded töötavad korrektselt.

## 1. Võrguseadete kontrollimine

Ava PowerShell ja käivita:

```powershell
ipconfig /all
```

Kontrolli järgmisi andmeid:

- Aktiivne võrguadapter.
- IPv4-aadress.
- Vaikelüüs (Default Gateway).
- DNS-serverid.
- Kas võrguühendus on aktiivne või katkestatud.

## 2. Vaikelüüsi ühenduse kontrollimine

Käivita:

```powershell
ipconfig
```

Leia väljalt **Default Gateway** vaikelüüsi aadress.

Seejärel käivita:

```powershell
ping <vaikelüüsi-aadress>
```

Asenda näidisväärtus tegeliku vaikelüüsi aadressiga.

Märkus: mõnes võrgus on ping-päringud blokeeritud. Seetõttu ei tähenda ebaõnnestunud ping alati, et vaikelüüs ei tööta.

## 3. DNS-i kontrollimine

Kontrolli, kas arvuti suudab domeeninime IP-aadressiks teisendada:

```powershell
nslookup example.com
```

POS-süsteemi jaoks vajaliku serveri kontrollimiseks kasuta teenusepakkuja poolt kinnitatud hostinime:

```powershell
Resolve-DnsName <teenusepakkuja-kinnitatud-hostinimi>
```

Ära kontrolli võrke ega süsteeme ilma vastava loata.

## 4. Probleemide tuvastamine

| Probleem | Kontroll | Võimalik järgmine samm |
|---|---|---|
| Võrguühendus puudub | Võrguadapter ja kaabel või Wi-Fi | Kontrolli füüsilist ühendust ja lubatud võrku |
| IPv4-aadress puudub või on vale | `ipconfig /all` | Kontrolli DHCP-seadeid koos võrguadministraatoriga |
| Vaikelüüs ei vasta | Vaikelüüsi aadress ja ühendus | Kontrolli kaablit, võrgupesa või Wi-Fi ühendust |
| Domeeninime ei leita | `nslookup` | Kontrolli DNS-i ja vajadusel pöördu võrguadministraatori poole |
| Internet töötab, kuid POS-teenus mitte | Teenusepakkuja olek ja kinnitatud hostinimi | Edasta probleem POS-süsteemi tehnilisele toele |
| Printer pole võrgus kättesaadav | Printeri IP-aadress ja tööjaama alamvõrk | Kontrolli printeri võrguseadeid |

## 5. Olulised ettevaatusabinõud

- Ping-päringute ebaõnnestumine võib olla tingitud võrgus kehtivatest piirangutest.
- Ära määra staatilist IP-aadressi ilma võrguadministraatori loata.
- Ära muuda ruuteri, tulemüüri, VLAN-i ega DHCP seadeid ilma vastava loata.
- Enne diagnostikaraporti jagamist kontrolli, et selles poleks isikuandmeid, sisemisi IP-aadresse ega seadmete tundlikke tunnuseid.
- Dokumenteeri kontrolli tulemused ja vajadusel edasta probleem tehnilisele toele.