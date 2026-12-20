$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
function Invoke-CheckedPython {
    & $script:pythonPath @args
    if ($LASTEXITCODE -ne 0) { throw "Python failed. See the error above." }
}
$script:pythonPath = Join-Path $PWD 'hw08\.venv\Scripts\python.exe'
if (!(Test-Path $script:pythonPath)) {
    py -3.12 -m venv hw08\.venv
    if ($LASTEXITCODE -ne 0) { throw 'Install Python 3.12 x64 with the py launcher.' }
}
Invoke-CheckedPython -m pip install -c hw06/constraints.txt -r hw08/requirements.txt
Invoke-CheckedPython -m pytest -q hw08/test_api.py
Write-Host 'Open http://127.0.0.1:8000/docs in your browser. Ctrl+C stops the server.'
Invoke-CheckedPython -m uvicorn hw08.api:app --host 127.0.0.1 --port 8000
