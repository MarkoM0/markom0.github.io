# Aeglase arvuti probleemide lahendamine

## 1. Probleemi kirjeldus

Kasutaja arvuti töötab tavapärasest aeglasemalt. Rakenduste avamine võtab kaua aega, süsteem reageerib viivitusega või arvuti kasutamine on üldiselt aeglane.

## 2. Võimalikud põhjused

- Liiga palju rakendusi käivitub koos Windowsiga.
- Taustal töötab palju protsesse.
- RAM-i või protsessori kasutus on suur.
- Kettal on vähe vaba ruumi.
- Windowsi uuendused on pooleli.
- Süsteemifailid on kahjustatud.

## 3. Probleemi kontrollimine

### Task Manager

Ava Task Manager klahvikombinatsiooniga:

`Ctrl + Shift + Esc`

Kontrolli järgmisi näitajaid:

- **CPU** – protsessori kasutus.
- **Memory** – RAM-i kasutus.
- **Disk** – ketta kasutus.
- **Startup apps** – Windowsiga käivituvad rakendused.

Vaata, kas mõni protsess kasutab tavapärasest rohkem süsteemiressursse.

### Töötavate protsesside kontrollimine PowerShellis

Järgmine käsk kuvab protsessid, mille kogunenud CPU kasutusaeg on suurim:

```powershell
Get-Process | Sort-Object CPU -Descending | Select-Object -First 10
```

See näitab protsessi kogunenud protsessoriaega, mitte hetke CPU kasutusprotsenti. Hetke kasutuse kontrollimiseks on sobivam Task Manager.

### Kettaruumi kontrollimine

```powershell
Get-Volume
```

Käsk kuvab ketaste ja köidete infot, sealhulgas vaba ruumi.

### Süsteemiinfo kontrollimine

```powershell
Get-ComputerInfo
```

See kuvab arvuti ja operatsioonisüsteemi kohta tehnilist infot.

### Süsteemifailide kontrollimine

Ava Command Prompt administraatori õigustes ja käivita:

```cmd
sfc /scannow
```

See kontrollib Windowsi süsteemifaile ja proovib leitud kahjustusi parandada.

### Windows Update

Kontrolli, kas Windows Update'is on pooleliolevaid uuendusi või paigaldusprobleeme.

## 4. Võimalik lahendus

Kui arvuti aeglustumise põhjuseks on liiga palju käivitusrakendusi:

1. Ava Task Manager.
2. Vali **Startup apps**.
3. Vaata üle automaatselt käivituvad rakendused.
4. Keela mittevajalikud rakendused, mille automaatset käivitamist pole vaja.

Ära keela tundmatuid süsteemiprotsesse ega turvatarkvara.

Kui probleem püsib, kontrolli vaba kettaruumi, Windows Update'i ja süsteemifailide seisukorda.

## 5. Tulemuse kontrollimine

- Arvuti käivitub kiiremini.
- Taustal töötab vähem mittevajalikke rakendusi.
- CPU, RAM-i ja ketta kasutus on tavapärasem.
- Rakendused avanevad sujuvamalt.

## 6. Näidisjuhtum

**Probleem:** arvuti käivitub aeglaselt ja reageerib viivitusega.

**Kontroll:** Task Manager näitas mitut mittevajalikku käivitusrakendust ja taustaprotsessi.

**Lahendus:** mittevajalike rakenduste automaatne käivitamine keelati.

**Tulemus:** arvuti käivitumine ja tavapärane kasutamine muutusid sujuvamaks.

*See on õppeprojekti raames koostatud simuleeritud juhtum.