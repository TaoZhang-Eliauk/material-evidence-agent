$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot

$token = Get-Clipboard -Raw
if ([string]::IsNullOrWhiteSpace($token)) { throw "Clipboard is empty. Copy the Bailian API Key first." }

$python = Join-Path $ProjectRoot ".venv-mineru\Scripts\python.exe"
$script = Join-Path $ProjectRoot "scripts\llm_extract_core_v1.py"
$prompt = Join-Path $ProjectRoot "prompts\material_extraction_system_v2.txt"
$hostFile = Join-Path $ProjectRoot "config\bailian_host.txt"
$manifest = Join-Path $ProjectRoot "data\extracted\core_v1\llm_v2_retry_manifest.json"
foreach ($path in @($python, $script, $prompt, $hostFile, $manifest)) {
    if (-not (Test-Path -LiteralPath $path)) { throw "Required file was not found: $path" }
}

$apiHost = (Get-Content -LiteralPath $hostFile -Raw -Encoding UTF8).Trim()
if ([string]::IsNullOrWhiteSpace($apiHost)) { throw "Bailian API Host is empty." }

$env:DASHSCOPE_API_KEY = $token.Trim()
$env:LLM_BASE_URL = $apiHost
$env:LLM_MODEL = "qwen3.7-plus"
$env:LLM_SYSTEM_PROMPT = $prompt
Set-Clipboard -Value " "

try {
    & $python $script --input-manifest $manifest
    if ($LASTEXITCODE -ne 0) { throw "Retry-segment LLM extraction failed with exit code $LASTEXITCODE." }
}
finally {
    Remove-Item Env:DASHSCOPE_API_KEY -ErrorAction SilentlyContinue
    Remove-Item Env:LLM_BASE_URL -ErrorAction SilentlyContinue
    Remove-Item Env:LLM_MODEL -ErrorAction SilentlyContinue
    Remove-Item Env:LLM_SYSTEM_PROMPT -ErrorAction SilentlyContinue
    Remove-Variable token -ErrorAction SilentlyContinue
    Remove-Variable apiHost -ErrorAction SilentlyContinue
}

