# Kasutaja ligipääsu probleemide lahendamine

## 1. Probleemi kirjeldus

Kasutaja ei pääse ligi vajalikule failile, kaustale, rakendusele või süsteemiressursile. Võimalik, et kasutajakontol puuduvad vajalikud õigused või konto ei kuulu õigesse kasutajagruppi.

## 2. Võimalikud põhjused

- Kasutajakontol puuduvad vajalikud õigused.
- Kasutaja ei kuulu õigesse gruppi.
- Faili või kausta õigused on valesti seadistatud.
- Kasutajakonto on keelatud.
- Ligipääs on piiratud turvapoliitikaga.

## 3. Probleemi kontrollimine

### Kohalike kasutajakontode kontrollimine

Ava PowerShell ja käivita:

```powershell
Get-LocalUser
```

See kuvab arvutis olevad kohalikud kasutajakontod.

### Kohalike gruppide kontrollimine

```powershell
Get-LocalGroup
```

See kuvab arvutis olevad kohalikud kasutajagrupid.

### Kasutajagrupi liikmete kontrollimine

Näiteks Users grupi liikmete kuvamiseks:

```powershell
Get-LocalGroupMember -Group "Users"
```

Administraatorite grupi kontrollimiseks:

```powershell
Get-LocalGroupMember -Group "Administrators"
```

Need käsud kontrollivad kohalikke Windowsi gruppe, mitte domeenikeskkonna gruppe.

### Failide ja kaustade õiguste kontrollimine

Kausta õiguste kontrollimiseks kasuta:

```cmd
icacls "C:\Users\Public"
```

See kuvab määratud kasutajate ja gruppide õigused.

Ligipääs võib sõltuda nii jagamisõigustest (Share Permissions) kui ka NTFS-õigustest.

## 4. Võimalik lahendus

Kui kasutajal puuduvad vajalikud õigused:

1. Kontrolli, millisele ressursile kasutaja ligipääsu vajab.
2. Kontrolli olemasolevaid õigusi.
3. Veendu, et ligipääsu andmine on põhjendatud.
4. Lisa kasutajale ainult vajalikud õigused.
5. Kontrolli, kas ligipääs töötab.

Õiguste määramisel järgi vähimate õiguste põhimõtet (Principle of Least Privilege). Kasutajale ei tohiks anda administraatoriõigusi, kui need pole tööülesannete täitmiseks vajalikud.

## 5. Tulemuse kontrollimine

- Kasutajakonto on aktiivne.
- Kasutaja kuulub vajalikku gruppi.
- Vajalikud faili- või kaustaõigused on määratud.
- Kasutaja saab soovitud ressurssi avada.

## 6. Näidisjuhtum

**Probleem:** kasutaja ei saa avada vajalikku jagatud kausta.

**Kontroll:** kasutajal puudus vajalik ligipääsuõigus.

**Lahendus:** kontrolliti kausta õigusi ning kasutajale määrati põhjendatud ligipääs.

**Tulemus:** kasutaja sai kausta avada.

*See on õppeprojekti raames koostatud simuleeritud juhtum.