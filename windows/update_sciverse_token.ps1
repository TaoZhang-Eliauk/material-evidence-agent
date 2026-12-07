$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot

$token = (Get-Clipboard -Raw).Trim()
if ([string]::IsNullOrWhiteSpace($token) -or $token.Length -lt 10) {
    throw "Clipboard token is empty or too short. Copy the full token and retry."
}

$python = Join-Path $ProjectRoot ".venv-sciverse\Scripts\python.exe"
if (-not (Test-Path -LiteralPath $python)) {
    throw "Sciverse virtual environment not found: $python"
}

$env:SCIVERSE_API_TOKEN = $token
try {
    & $python -c "import os; from sciverse.credentials import save_credentials; save_credentials(os.environ['SCIVERSE_API_TOKEN']); print('Token updated')"
    if ($LASTEXITCODE -ne 0) {
        throw "Token update failed. Python exit code: $LASTEXITCODE"
    }
}
finally {
    Remove-Item Env:\SCIVERSE_API_TOKEN -ErrorAction SilentlyContinue
    Set-Clipboard -Value $null
    Remove-Variable token -ErrorAction SilentlyContinue
}
