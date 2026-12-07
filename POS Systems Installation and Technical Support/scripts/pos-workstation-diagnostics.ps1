
<#
.SYNOPSIS
    Ainult lugemiseks mõeldud diagnostikaraport Windowsi POS-tööjaamale.

.DESCRIPTION
    Kogub põhilist teavet operatsioonisüsteemi, ketta,
    võrguadapterite, IP-seadistuse, DNS-i, printerite
    ja Print Spooleri teenuse kohta.

    Ei muuda seadeid, paigalda tarkvara, prindi dokumente,
    skanni võrke ega edasta andmeid.

    Enne raporti jagamist või avaldamist kontrolli selle sisu
    ja eemalda tundlikud andmed.

.EXAMPLE
    .\pos-workstation-diagnostics.ps1
#>

$ErrorActionPreference = "Continue"

$scriptDirectory = Split-Path -Parent $MyInvocation.MyCommand.Path
$reportDirectory = Join-Path $scriptDirectory "Reports"
if (-not (Test-Path $reportDirectory)) {
    New-Item -ItemType Directory -Path $reportDirectory -Force | Out-Null
}

$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$reportPath = Join-Path $reportDirectory "POS-Diagnostics-$timestamp.txt"

function Add-Section {
    param([string]$Title)
    "`r`n" + ("=" * 72) | Out-File -FilePath $reportPath -Append -Encoding utf8
    $Title | Out-File -FilePath $reportPath -Append -Encoding utf8
    ("=" * 72) | Out-File -FilePath $reportPath -Append -Encoding utf8
}

"POS-TÖÖJAAMA DIAGNOSTIKARAPORT" | Out-File -FilePath $reportPath -Encoding utf8
"Koostatud: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')" | Out-File -FilePath $reportPath -Append -Encoding utf8
"Arvuti: $env:COMPUTERNAME" | Out-File -FilePath $reportPath -Append -Encoding utf8
"Märkus: Enne raporti jagamist kontrolli selle sisu ja eemalda tundlikud andmed." | Out-File -FilePath $reportPath -Append -Encoding utf8

Add-Section "OPERATSIOONISÜSTEEM"
try {
    Get-CimInstance Win32_OperatingSystem |
        Select-Object Caption, Version, BuildNumber, OSArchitecture, LastBootUpTime |
        Format-List | Out-String |
        Out-File -FilePath $reportPath -Append -Encoding utf8
} catch {
    "Operatsioonisüsteemi teavet ei õnnestunud lugeda: $($_.Exception.Message)" |
        Out-File -FilePath $reportPath -Append -Encoding utf8
}

Add-Section "KETTARUUM"
try {
    Get-CimInstance Win32_LogicalDisk -Filter "DriveType=3" |
        Select-Object DeviceID,
            @{Name="SizeGB";Expression={[math]::Round($_.Size / 1GB, 2)}},
            @{Name="FreeGB";Expression={[math]::Round($_.FreeSpace / 1GB, 2)}} |
        Format-Table -AutoSize | Out-String |
        Out-File -FilePath $reportPath -Append -Encoding utf8
} catch {
    "Ketta teavet ei õnnestunud lugeda: $($_.Exception.Message)" |
        Out-File -FilePath $reportPath -Append -Encoding utf8
}

Add-Section "VÕRGUADAPTERID"
try {
    Get-NetAdapter -ErrorAction Stop |
        Select-Object Name, InterfaceDescription, Status, LinkSpeed |
        Format-Table -AutoSize | Out-String |
        Out-File -FilePath $reportPath -Append -Encoding utf8
} catch {
    "Võrguadapterite teabe lugemine ebaõnnestus: $($_.Exception.Message)" |
        Out-File -FilePath $reportPath -Append -Encoding utf8
}

Add-Section "IP-SEADISTUS"
try {
    Get-NetIPConfiguration |
        Format-List InterfaceAlias, IPv4Address, IPv4DefaultGateway, DNSServer |
        Out-String |
        Out-File -FilePath $reportPath -Append -Encoding utf8
} catch {
    "IP-seadistuse teavet ei õnnestunud lugeda: $($_.Exception.Message)" |
        Out-File -FilePath $reportPath -Append -Encoding utf8
}

Add-Section "DNS-TEST"
try {
    Resolve-DnsName "example.com" -ErrorAction Stop |
        Select-Object Name, Type, IPAddress |
        Format-Table -AutoSize | Out-String |
        Out-File -FilePath $reportPath -Append -Encoding utf8
} catch {
    "Domeeninime example.com DNS-päring ebaõnnestus: $($_.Exception.Message)" |
        Out-File -FilePath $reportPath -Append -Encoding utf8
}

Add-Section "WINDOWSI PRINTERID"
try {
    Get-Printer -ErrorAction Stop |
        Select-Object Name, DriverName, PortName, PrinterStatus, Shared |
        Format-Table -AutoSize | Out-String |
        Out-File -FilePath $reportPath -Append -Encoding utf8
} catch {
    "Printerite teavet ei õnnestunud lugeda: $($_.Exception.Message)" |
        Out-File -FilePath $reportPath -Append -Encoding utf8
}

Add-Section "PRINT SPOOLERI TEENUS"
try {
    Get-Service -Name Spooler -ErrorAction Stop |
        Select-Object Name, Status, StartType |
        Format-List | Out-String |
        Out-File -FilePath $reportPath -Append -Encoding utf8
} catch {
    "Print Spooleri teenuse teavet ei õnnestunud lugeda: $($_.Exception.Message)" |
        Out-File -FilePath $reportPath -Append -Encoding utf8
}

Add-Section "RAPORTI LÕPP"
"Diagnostika lõpetatud. Arvuti seadistusi ei muudetud." |
    Out-File -FilePath $reportPath -Append -Encoding utf8

Write-Host "Diagnostikaraport on loodud:"
Write-Host $reportPath
Write-Host ""
Write-Host "Enne raporti jagamist kontrolli ja eemalda isikuandmed ning tundlik teave."
