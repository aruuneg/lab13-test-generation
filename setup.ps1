$ErrorActionPreference = "Stop"

$root = $PSScriptRoot
$pythonDir = Join-Path $root ".tools\python"
$sitePackages = Join-Path $pythonDir "Lib\site-packages"
$archive = Join-Path $root ".tools\python-embed.zip"
$bootstrap = Join-Path $root ".tools\get-pip.py"

New-Item -ItemType Directory -Force (Join-Path $root ".tools") | Out-Null
if (-not (Test-Path (Join-Path $pythonDir "python.exe"))) {
    Invoke-WebRequest "https://www.python.org/ftp/python/3.12.10/python-3.12.10-embed-amd64.zip" -OutFile $archive
    Expand-Archive -LiteralPath $archive -DestinationPath $pythonDir -Force
    $pth = Join-Path $pythonDir "python312._pth"
    [System.IO.File]::WriteAllText(
        $pth,
        "python312.zip`r`n.`r`nLib\site-packages`r`nimport site`r`n",
        [System.Text.Encoding]::ASCII
    )
}

New-Item -ItemType Directory -Force $sitePackages | Out-Null
$python = Join-Path $pythonDir "python.exe"
if (-not (Test-Path (Join-Path $sitePackages "pip"))) {
    Invoke-WebRequest "https://bootstrap.pypa.io/get-pip.py" -OutFile $bootstrap
    & $python $bootstrap --target $sitePackages
    if ($LASTEXITCODE -ne 0) { throw "pip bootstrap failed with exit code $LASTEXITCODE" }
}

& $python -m pip install --upgrade --target $sitePackages -r (Join-Path $root "requirements.txt")
if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed with exit code $LASTEXITCODE" }
& $python -m pytest --version
if ($LASTEXITCODE -ne 0) { throw "pytest verification failed with exit code $LASTEXITCODE" }
