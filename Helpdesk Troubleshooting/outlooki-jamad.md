# Outlooki probleemide lahendamine

## 1. Probleemi kirjeldus

Kasutajal on probleeme Microsoft Outlooki kasutamisega. Näiteks ei saabu uued e-kirjad, sõnumeid ei saa välja saata või Outlook ei loo ühendust postkastiga.

## 2. Võimalikud põhjused

- Internetiühendus ei tööta.
- Outlook on lülitatud võrguühenduseta režiimi (Work Offline).
- Outlooki rakendus ei reageeri korrektselt.
- Postkast on täis.
- Outlooki profiil on vigane.
- Microsoft 365 teenuses esineb tõrge.

## 3. Probleemi kontrollimine

### Internetiühenduse kontrollimine

Ava PowerShell või Command Prompt ja käivita:

```powershell
ping 8.8.8.8
```

DNS-i kontrollimiseks kasuta:

```powershell
nslookup outlook.office.com
```

### Outlooki ühenduse kontrollimine

Kontrolli Outlookis, kas **Work Offline** režiim on sisse lülitatud.

Kui see on aktiivne, lülita see välja ja proovi kirju uuesti saata ning vastu võtta.

### Outlooki taaskäivitamine

1. Sulge Outlook täielikult.
2. Käivita rakendus uuesti.
3. Kontrolli, kas e-kirjade saatmine ja vastuvõtmine töötab.

### Outlooki turvarežiim

Probleemide korral saab Outlooki käivitada turvarežiimis:

```powershell
outlook.exe /safe
```

See aitab kontrollida, kas probleemi põhjustab mõni lisandmoodul.

### Postkasti mahu kontrollimine

Kontrolli, kas postkast on täis. Täis postkast võib takistada uute kirjade vastuvõtmist või saatmist.

### Outlooki profiil

Kui probleem püsib, võib kontrollida Outlooki profiili:

**Control Panel → Mail → Show Profiles**

Sealt saab vajadusel luua uue Outlooki profiili.

## 4. Võimalik lahendus

Kui Outlook on võrguühenduseta režiimis, lülita **Work Offline** välja.

Kui probleem ei lahene, kontrolli internetiühendust, postkasti mahtu ja Outlooki profiili.

Microsoft 365 teenuse võimalikke katkestusi saab organisatsiooni keskkonnas kontrollida Microsoft 365 Admin Centeri Service Health vaatest. See eeldab vastavaid administraatori õigusi.

## 5. Tulemuse kontrollimine

- Outlook loob ühenduse.
- Uued e-kirjad saabuvad.
- E-kirju saab edukalt saata.
- Rakendus ei kuva enam ühenduse veateateid.

## 6. Näidisjuhtum

**Probleem:** kasutaja ei saa Outlookis e-kirju saata ega vastu võtta.

**Kontroll:** Outlook oli lülitatud Work Offline režiimi.

**Lahendus:** võrguühenduseta režiim lülitati välja.

**Tulemus:** Outlook taastas ühenduse ning e-kirjade saatmine ja vastuvõtmine töötas.

*See on õppeprojekti raames koostatud simuleeritud juhtum.