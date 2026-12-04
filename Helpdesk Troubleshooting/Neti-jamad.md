# 02 – Võrguühenduse probleemide diagnostika

## 1. Probleemi kirjeldus

Kasutaja annab teada, et tema arvuti ei pääse internetti.

Veebilehed ei avane ning internetiühendust vajavad rakendused ei tööta.

Probleem võib puudutada ainult ühte arvutit või tervet võrku.

## 2. Esmane hindamine

Võimalikud probleemi põhjused:

- Võrgukaabel on lahti ühendatud.
- Wi-Fi on välja lülitatud või vale võrguga ühendatud.
- Arvutil on vale IP-konfiguratsioon.
- DNS-i nimepäringud ei tööta.
- Vaikelüüsile puudub ühendus.
- Võrguadapteris esineb tõrge.
- Ruuter või võrguteenus ei tööta.

## 3. Veaotsingu sammud

### Samm 1 – Võrguühenduse kontrollimine

Kontrolli:
- Kas Wi-Fi on sisse lülitatud ja ühendatud õige võrguga.
- Kas Etherneti kaabel on korralikult ühendatud.
- Kas lennukirežiim on välja lülitatud.

### Samm 2 – IP-konfiguratsiooni kontrollimine

Ava käsuviip (Command Prompt) ja käivita:

```cmd
ipconfig /all
```

Kontrolli järgmisi andmeid:
- IPv4 aadress.
- Alamvõrgumask (Subnet Mask).
- Vaikelüüs (Default Gateway).
- DNS-serverid.

Kui IPv4 aadress algab numbritega `169.254`, võib see viidata sellele, et arvuti ei saanud DHCP-serverilt IP-aadressi.

### Samm 3 – Võrguühenduse testimine

TCP/IP kohaliku võrgupinu kontrollimiseks:

```cmd
ping 127.0.0.1
```

Vaikelüüsiga ühenduse kontrollimiseks:

```cmd
ping 192.168.1.1
```

Asenda näidisaadress `ipconfig` käsuga leitud tegeliku vaikelüüsi aadressiga.

Välise IP-aadressiga ühenduse kontrollimiseks:

```cmd
ping 8.8.8.8
```

DNS-i toimimise kontrollimiseks:

```cmd
nslookup google.com
```

### Samm 4 – IP-konfiguratsiooni uuendamine

Kui arvutil puudub korrektne DHCP-konfiguratsioon, saab proovida IP-aadressi vabastamist ja uuendamist:

```cmd
ipconfig /release
ipconfig /renew
```

Need käsud vabastavad olemasoleva DHCP-aadressi ja küsivad serverilt uue konfiguratsiooni.

### Samm 5 – DNS-vahemälu tühjendamine

DNS-i probleemide korral käivita:

```cmd
ipconfig /flushdns
```

Seejärel kontrolli DNS-i toimimist uuesti:

```cmd
nslookup google.com
```

## 4. Probleemi algpõhjus

Selle simulatsiooni puhul oli probleemi põhjuseks vale võrgukonfiguratsioon, mis takistas arvutil võrku pääsemist.

## 5. Lahendus

Kontrolliti arvuti võrgukonfiguratsiooni ning uuendati IP-aadressi.

DNS-i toimimist ja võrguühendust kontrolliti `ping` ja `nslookup` käskudega.

Simuleeritud olukorras taastus arvuti internetiühendus.

## 6. Ennetamine

- Hoida võrgukaardi draiverid ajakohasena.
- Kontrollida DHCP-konfiguratsiooni.
- Jälgida võrguühenduse toimimist.
- Dokumenteerida korduvad võrguprobleemid.
- Kontrollida regulaarselt Wi-Fi ja võrgukaablite ühendusi.

## 7. Kasutatud tööriistad

- Command Prompt (CMD)
- `ipconfig`
- `ping`
- `nslookup`
- Windowsi võrguseaded

## 8. Tulemus

Simuleeritud olukorras lahendati võrguühenduse probleem.

Harjutus demonstreerib teadmisi IP-konfiguratsiooni analüüsimisest, DNS-i diagnostikast ja põhilistest võrguprobleemide lahendamise meetoditest.