$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot

$token = Get-Clipboard -Raw
if ([string]::IsNullOrWhiteSpace($token)) {
    throw "Clipboard is empty. Copy the DashScope (Bailian) API key first."
}

$python = Join-Path $ProjectRoot ".venv-mineru\Scripts\python.exe"
$script = Join-Path $ProjectRoot "scripts\llm_extract_pilot.py"
$hostFile = Join-Path $ProjectRoot "config\bailian_host.txt"
if (-not (Test-Path -LiteralPath $python)) {
    throw "MinerU Python environment was not found."
}
if (-not (Test-Path -LiteralPath $hostFile)) {
    throw "Bailian API Host is not configured. Run .\save_bailian_host.cmd first."
}

$apiHost = (Get-Content -LiteralPath $hostFile -Raw -Encoding UTF8).Trim()
if ([string]::IsNullOrWhiteSpace($apiHost)) {
    throw "Bailian API Host is empty."
}

$env:DASHSCOPE_API_KEY = $token.Trim()
$env:LLM_BASE_URL = $apiHost
$env:LLM_MODEL = "qwen3.7-plus"
Set-Clipboard -Value " "

try {
    & $python $script
    if ($LASTEXITCODE -ne 0) {
        throw "LLM extraction failed with exit code $LASTEXITCODE."
    }
}
finally {
    Remove-Item Env:DASHSCOPE_API_KEY -ErrorAction SilentlyContinue
    Remove-Item Env:LLM_BASE_URL -ErrorAction SilentlyContinue
    Remove-Item Env:LLM_MODEL -ErrorAction SilentlyContinue
    Remove-Variable token -ErrorAction SilentlyContinue
    Remove-Variable apiHost -ErrorAction SilentlyContinue
}
