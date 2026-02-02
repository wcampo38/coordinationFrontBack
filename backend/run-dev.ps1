<#
Simple helper to prepare a Python 3.10 venv, install requirements and run tests.

Usage (PowerShell):
  .\run-dev.ps1            # use default Python 3.10
  .\run-dev.ps1 -PythonVersion 3.11

Notes:
- This script will run pip and pytest using the venv python executable; it cannot activate the venv in the caller shell.
- If Python 3.10 is not installed, install it (or use Docker Compose).
#>

param(
    [string]$PythonVersion = "3.10"
)

Write-Host "Searching for Python $PythonVersion..."

$pyExe = $null
try {
    $pyPath = Get-Command py -ErrorAction SilentlyContinue
    if ($pyPath) {
        $resolved = & py -$PythonVersion -c "import sys; print(sys.executable)" 2>$null
        if ($LASTEXITCODE -eq 0 -and $resolved) { $pyExe = $resolved.Trim() }
    }
} catch { }

if (-not $pyExe) {
    $pythonCmd = Get-Command python -ErrorAction SilentlyContinue
    if ($pythonCmd) { $pyExe = $pythonCmd.Source }
}

if (-not $pyExe) {
    Write-Host "Python $PythonVersion not found. Install Python $PythonVersion or use Docker Compose." -ForegroundColor Red
    exit 1
}

Write-Host "Using Python executable: $pyExe"

$venvDir = Join-Path $PSScriptRoot "venv"
if (-not (Test-Path $venvDir)) {
    Write-Host "Creating virtual environment at $venvDir..."
    & $pyExe -m venv $venvDir
    if ($LASTEXITCODE -ne 0) { Write-Host "Failed to create venv" -ForegroundColor Red; exit 2 }
} else {
    Write-Host "Virtual environment already exists at $venvDir"
}

$venvPython = Join-Path $venvDir "Scripts\python.exe"
if (-not (Test-Path $venvPython)) {
    Write-Host "Could not find venv python at $venvPython" -ForegroundColor Red
    exit 3
}

Write-Host "Upgrading pip and installing requirements..."
& $venvPython -m pip install --upgrade pip
& $venvPython -m pip install -r "$PSScriptRoot\requirements.txt"
if ($LASTEXITCODE -ne 0) { Write-Host "Failed to install requirements" -ForegroundColor Red; exit 4 }

Write-Host "Installing pytest..."
& $venvPython -m pip install pytest
if ($LASTEXITCODE -ne 0) { Write-Host "Failed to install pytest" -ForegroundColor Red; exit 5 }

Write-Host "Running tests (pytest)..."
& $venvPython -m pytest -q
$exitCode = $LASTEXITCODE

if ($exitCode -eq 0) { Write-Host "Tests passed." -ForegroundColor Green } else { Write-Host "Tests finished with exit code $exitCode" -ForegroundColor Yellow }
exit $exitCode
