$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$outputDir = Join-Path $root "data\pdf\core_v1"
New-Item -ItemType Directory -Force -Path $outputDir | Out-Null

$papers = @(
    @{ Id = "R2"; Doi = "10.1016/j.jpowsour.2023.233579"; Urls = @("https://doi.org/10.1016/j.jpowsour.2023.233579") },
    @{ Id = "R3"; Doi = "10.26434/chemrxiv.12349703"; Urls = @(
        "https://s3-eu-west-1.amazonaws.com/itempdf74155353254prod/12349703/Mechanistic_Origin_of_Superionic_Lithium_Diffusion_in_Anion-Disordered_Li6PS5X_Argyrodites_v1.pdf",
        "https://chemrxiv.org/engage/api-gateway/chemrxiv/assets/orp/resource/item/60c7556c702a9ba9f218c6e0/original/mechanistic-origin-of-superionic-lithium-diffusion-in-anion-disordered-li6ps5x-argyrodites.pdf"
    ) },
    @{ Id = "R5"; Doi = "10.1002/aesr.202200197"; Urls = @(
        "https://pure.tudelft.nl/ws/portalfiles/portal/218232247/Adv_Energy_and_Sustain_Res_-_2023_-_Wang_-_Effect_of_Processing_on_Structure_and_Ionic_Conductivity_of_Chlorine_Rich.pdf",
        "https://d-nb.info/1280186720/34"
    ) },
    @{ Id = "R7"; Doi = "10.1021/acsami.8b07476"; Urls = @(
        "https://europepmc.org/articles/PMC6172600?pdf=render",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC6172600/pdf"
    ) },
    @{ Id = "R9"; Doi = "10.1021/acs.chemmater.2c02343"; Urls = @("https://www.osti.gov/servlets/purl/1896963") },
    @{ Id = "R13"; Doi = "10.1039/c9cp00664h"; Urls = @(
        "https://pubs.rsc.org/en/content/articlepdf/2019/cp/c9cp00664h?page=search",
        "https://pubs.rsc.org/en/content/articlepdf/2019/cp/c9cp00664h"
    ) },
    @{ Id = "R14"; Doi = "10.48550/arxiv.2503.13142"; Urls = @("https://arxiv.org/pdf/2503.13142v1") }
)

$audit = @()
foreach ($paper in $papers) {
    $safeDoi = $paper.Doi -replace "[^A-Za-z0-9._-]", "_"
    $destination = Join-Path $outputDir ("{0}_{1}.pdf" -f $paper.Id, $safeDoi)
    if (Test-Path -LiteralPath $destination) {
        $existingBytes = [System.IO.File]::ReadAllBytes($destination)
        if ($existingBytes.Length -ge 5 -and [Text.Encoding]::ASCII.GetString($existingBytes, 0, 5) -eq "%PDF-") {
            $audit += [pscustomobject]@{
                id = $paper.Id; doi = $paper.Doi; url = ""; status = "existing"
                path = $destination; size_bytes = $existingBytes.Length
                sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $destination).Hash.ToLowerInvariant(); error = ""
            }
            Write-Output ("EXISTING {0} {1} bytes" -f $paper.Id, $existingBytes.Length)
            continue
        }
    }

    $downloaded = $false
    $errors = @()
    foreach ($url in $paper.Urls) {
        $temporary = "$destination.part"
        try {
            & curl.exe --fail --location --silent --show-error --max-time 180 `
                --user-agent "Mozilla/5.0" --referer ([Uri]$url).GetLeftPart('Authority') `
                --output $temporary $url
            if ($LASTEXITCODE -ne 0) {
                throw "curl exited with code $LASTEXITCODE"
            }

            $bytes = [System.IO.File]::ReadAllBytes($temporary)
            $isPdf = $bytes.Length -ge 5 -and [Text.Encoding]::ASCII.GetString($bytes, 0, 5) -eq "%PDF-"
            if (-not $isPdf) {
                throw "downloaded content is not a PDF"
            }

            Move-Item -Force -LiteralPath $temporary -Destination $destination
            $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $destination).Hash.ToLowerInvariant()
            $audit += [pscustomobject]@{
                id = $paper.Id; doi = $paper.Doi; url = $url; status = "downloaded"
                path = $destination; size_bytes = $bytes.Length; sha256 = $hash; error = ""
            }
            Write-Output ("DOWNLOADED {0} {1} bytes" -f $paper.Id, $bytes.Length)
            $downloaded = $true
            break
        }
        catch {
            $errors += ("{0}: {1}" -f $url, $_.Exception.Message)
            if (Test-Path -LiteralPath $temporary) {
                Remove-Item -Force -LiteralPath $temporary
            }
        }
    }
    if (-not $downloaded) {
        $audit += [pscustomobject]@{
            id = $paper.Id; doi = $paper.Doi; url = ($paper.Urls -join " | "); status = "failed"
            path = ""; size_bytes = 0; sha256 = ""; error = ($errors -join " || ")
        }
        Write-Warning ("FAILED {0}: {1}" -f $paper.Id, ($errors -join " || "))
    }
}

$auditPath = Join-Path $outputDir "download_audit.json"
$audit | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $auditPath -Encoding utf8
Write-Output "AUDIT $auditPath"
