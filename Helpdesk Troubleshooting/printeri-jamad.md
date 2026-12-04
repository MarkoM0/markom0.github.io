# Printeri probleemide lahendamine

## 1. Probleemi kirjeldus

Kasutaja ei saa dokumente printerisse printida. Printer võib olla ühendatud, kuid prinditööd jäävad järjekorda või printimist ei toimu.

## 2. Võimalikud põhjused

- Printer ei ole sisse lülitatud või ühendatud.
- Arvuti ei leia printerit.
- Prindijärjekorda on jäänud vigane töö.
- Windowsi Print Spooler teenus ei tööta.
- Printeri draiver on vigane või aegunud.
- Võrguprinteriga on ühenduse probleem.

## 3. Probleemi kontrollimine

### Füüsiline ühendus

1. Kontrolli, kas printer on sisse lülitatud.
2. Kontrolli USB- või võrgukaablit.
3. Veendu, et printeril ei oleks paberi- ega tinditõrget.

### Printeri olek Windowsis

Ava:

**Settings → Bluetooth & devices → Printers & scanners**

Kontrolli, kas printer on nimekirjas ja kas Windows kuvab veateateid.

### Prindijärjekord

Ava printeri seaded ja vaata, kas prindijärjekorras on pooleliolevaid või ebaõnnestunud töid.

Vajadusel tühista kinni jäänud prinditööd.

### Print Spooler teenuse kontrollimine

Ava PowerShell ja kontrolli teenuse olekut:

```powershell
Get-Service -Name Spooler
```

Kui teenus ei tööta, saab selle käivitada administraatori õigustes:

```powershell
Start-Service -Name Spooler
```

Teenuse taaskäivitamiseks:

```powershell
Restart-Service -Name Spooler
```

### Võrguprinteri ühenduse kontrollimine

Kui tegemist on võrguprinteriga, kontrolli printeri IP-aadressi kättesaadavust:

```powershell
ping 192.168.1.100
```

Asenda näidis-IP printeri tegeliku IP-aadressiga.

## 4. Võimalik lahendus

Kui printer on ühendatud, kuid prinditööd ei liigu, kontrolli Print Spooler teenust.

Kui teenus on peatunud, käivita see administraatori õigustes ning tee testprintimine.

Kui probleem püsib, kontrolli printeri draiverit Device Manageri kaudu.

## 5. Tulemuse kontrollimine

- Printer on Windowsis nähtav.
- Print Spooler teenus töötab.
- Prindijärjekord on tühi.
- Testdokument prinditakse edukalt.

## 6. Näidisjuhtum

**Probleem:** kasutaja ei saa dokumente printida.

**Kontroll:** printer oli ühendatud, kuid Print Spooler teenus ei töötanud.

**Lahendus:** teenus käivitati uuesti.

**Tulemus:** testprintimine õnnestus ja printer töötas korrektselt.

*See on õppeprojekti raames koostatud simuleeritud juhtum.