# Regénère les deux PDF du projet (rapport + présentation) depuis les HTML.
#   powershell -ExecutionPolicy Bypass -File scripts\3_BUILD_PDF.ps1
$root = (Join-Path $PSScriptRoot '..' | Resolve-Path).Path
Set-Location $root

$py = Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path $py)) { $py = 'python' }

$edge = @(
    "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe",
    "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
    "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
    "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1

if (-not $edge) {
    Write-Host 'Edge ou Chrome est nécessaire pour imprimer les PDF.' -ForegroundColor Red
    exit 1
}

function Build-Pdf($builder, $html, $pdf) {
    Write-Host "== $builder" -ForegroundColor Cyan
    & $py $builder
    if ($LASTEXITCODE -ne 0) { Write-Host "Échec de $builder" -ForegroundColor Red; exit 1 }

    $src = ([System.Uri]::new((Resolve-Path $html).Path)).AbsoluteUri
    $out = Join-Path $root $pdf
    & $edge --headless=new --disable-gpu --no-pdf-header-footer `
        --run-all-compositor-stages-before-draw --virtual-time-budget=8000 `
        --print-to-pdf="$out" $src 2>&1 | Out-Null

    if (Test-Path $out) {
        $ko = [math]::Round((Get-Item $out).Length / 1KB)
        Write-Host "   -> $pdf ($ko Ko)" -ForegroundColor Green
    } else {
        Write-Host "   -> échec de l'impression de $pdf" -ForegroundColor Red
    }
}

Build-Pdf 'docs\rapport\build_report.py' 'docs\rapport\rapport.html' 'Rapport_ExamGuard_IoT.pdf'
Build-Pdf 'docs\rapport\build_presentation.py' 'docs\rapport\presentation.html' 'Presentation_ExamGuard_IoT.pdf'

Write-Host 'Terminé : Rapport_ExamGuard_IoT.pdf et Presentation_ExamGuard_IoT.pdf à la racine.' -ForegroundColor Green
