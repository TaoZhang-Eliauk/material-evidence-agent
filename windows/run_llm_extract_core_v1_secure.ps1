$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot

$token = Get-Clipboard -Raw
if ([string]::IsNullOrWhiteSpace($token)) {
    throw "Clipboard is empty. Copy the Bailian API Key first."
}

$python = Join-Path $ProjectRoot ".venv-mineru\Scripts\python.exe"
$script = Join-Path $ProjectRoot "scripts\llm_extract_core_v1.py"
$prompt = Join-Path $ProjectRoot "prompts\material_extraction_system_v2.txt"
$hostFile = Join-Path $ProjectRoot "config\bailian_host.txt"
if (-not (Test-Path -LiteralPath $python)) { throw "MinerU Python environment was not found." }
if (-not (Test-Path -LiteralPath $script)) { throw "Batch extraction script was not found." }
if (-not (Test-Path -LiteralPath $prompt)) { throw "V2 prompt was not found." }
if (-not (Test-Path -LiteralPath $hostFile)) { throw "Bailian API Host is not configured." }

$apiHost = (Get-Content -LiteralPath $hostFile -Raw -Encoding UTF8).Trim()
if ([string]::IsNullOrWhiteSpace($apiHost)) { throw "Bailian API Host is empty." }

$env:DASHSCOPE_API_KEY = $token.Trim()
$env:LLM_BASE_URL = $apiHost
$env:LLM_MODEL = "qwen3.7-plus"
$env:LLM_SYSTEM_PROMPT = $prompt
Set-Clipboard -Value " "

try {
    & $python $script
    if ($LASTEXITCODE -ne 0) { throw "Batch LLM extraction failed with exit code $LASTEXITCODE." }
}
finally {
    Remove-Item Env:DASHSCOPE_API_KEY -ErrorAction SilentlyContinue
    Remove-Item Env:LLM_BASE_URL -ErrorAction SilentlyContinue
    Remove-Item Env:LLM_MODEL -ErrorAction SilentlyContinue
    Remove-Item Env:LLM_SYSTEM_PROMPT -ErrorAction SilentlyContinue
    Remove-Variable token -ErrorAction SilentlyContinue
    Remove-Variable apiHost -ErrorAction SilentlyContinue
}

