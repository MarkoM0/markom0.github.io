# 01 – Parooli lähtestamine ja sisselogimisprobleemid

## 1. Probleemi kirjeldus

Kasutaja pöördub IT-tugiteenuse poole, sest ta ei saa oma Windowsi arvutisse sisse logida.

Süsteem kuvab veateate, et sisestatud parool on vale, kuigi kasutaja arvates on ta sisestanud õiged andmed.

## 2. Esmane hindamine

Võimalikud probleemi põhjused:

- Sisestatud parool on vale.
- Caps Lock on sisse lülitatud.
- Klaviatuuri paigutus või keel on vale.
- Parool on aegunud.
- Kasutajakonto on lukustatud.
- Windowsi sisselogimisel esineb ajutine tõrge.

## 3. Veaotsingu sammud

### Samm 1 – Klaviatuuri seadete kontrollimine

Kontrolli:
- Kas Caps Lock on välja lülitatud.
- Kas valitud on õige klaviatuurikeel.
- Kas kasutaja sisestab õige parooli.

### Samm 2 – Kasutajakonto kontrollimine

Ettevõtte keskkonnas tuleb kontrollida, kas kasutajakonto on lukustatud või parool aegunud.

Kohalike Windowsi kasutajakontode kontrollimiseks saab administraator kasutada PowerShelli:

```powershell
Get-LocalUser
```

Käsk kuvab arvutis olevad kohalikud kasutajakontod ja nende oleku.

### Samm 3 – Konto lukustatuse kontrollimine

Domeenikonto puhul saab administraator kontrollida konto olekut Active Directory haldustööriistade abil.

Microsoft Entra ID keskkonnas saab kontrollida kasutaja sisselogimisajalugu ja konto olekut Microsoft Entra halduskeskuses.

### Samm 4 – Parooli lähtestamine

Kui selgub, et parool on vale või aegunud, tuleb järgida organisatsiooni parooli lähtestamise protseduuri.

Kohaliku Windowsi kasutajakonto parooli saab volitatud administraator lähtestada järgmise PowerShelli käsuga:

```powershell
Set-LocalUser -Name "username" -Password (Read-Host -AsSecureString)
```

Asenda `username` tegeliku kohaliku kasutajakonto nimega.

Käsk küsib uut parooli turvalisel kujul.

## 4. Probleemi algpõhjus

Selle simulatsiooni puhul oli probleemi põhjuseks kasutaja poolt sisestatud vale parool.

## 5. Lahendus

Kasutaja parool lähtestati vastavalt ette nähtud konto haldamise protseduurile.

Pärast parooli uuendamist sai kasutaja edukalt Windowsisse sisse logida.

## 6. Ennetamine

- Soovitada kasutajatel hoida paroole turvaliselt.
- Selgitada Caps Locki ja klaviatuurikeele mõju sisselogimisele.
- Järgida organisatsiooni paroolipoliitikat.
- Anda kasutajatele selged juhised parooli taastamiseks.

## 7. Kasutatud tööriistad

- Windows PowerShell
- Windowsi kasutajakontode haldus
- Microsoft Entra ID
- Active Directory

## 8. Tulemus

Simuleeritud olukorras lahendati kasutaja sisselogimisprobleem.

Harjutus demonstreerib teadmisi Windowsi kasutajakontode haldamisest, paroolidega seotud probleemide lahendamisest ja IT-tugiteenuse tööprotsessidest.

**Projekti tüüp:** dokumenteeritud simulatsioon, mitte päris ettevõtte kasutajakonto haldamine.