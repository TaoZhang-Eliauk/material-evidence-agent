$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot

$apiHost = Get-Clipboard -Raw
if ([string]::IsNullOrWhiteSpace($apiHost)) {
    throw "Clipboard is empty. Copy the API Host first."
}

$apiHost = $apiHost.Trim().TrimEnd("/")
if ($apiHost -notmatch '^https://[^\s]+\.aliyuncs\.com(?:/[^\s]*)?/compatible-mode/v1$') {
    throw "Clipboard does not look like a Bailian OpenAI-compatible API Host."
}

$configDir = Join-Path $ProjectRoot "config"
$hostFile = Join-Path $configDir "bailian_host.txt"
New-Item -ItemType Directory -Force -Path $configDir | Out-Null
[System.IO.File]::WriteAllText($hostFile, $apiHost + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))
Set-Clipboard -Value " "
Remove-Variable apiHost

Write-Host "Bailian API Host saved. It is not a secret."
