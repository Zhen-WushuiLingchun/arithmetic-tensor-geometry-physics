# Optional. Use an already compiled mathlib checkout without modifying the shared manifest.
param([string] $Packages = 'D:\lean\mathlib-v4.36.0\.lake\packages')
$ErrorActionPreference = 'Stop'
$spec = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'lake-manifest.json') -Raw | ConvertFrom-Json
$overrides = foreach ($p in $spec.packages) {
    $directory = (Resolve-Path -LiteralPath (Join-Path $Packages $p.name)).Path
    $head = git -C $directory rev-parse --verify HEAD
    if ($LASTEXITCODE -ne 0 -or $head -ne $p.rev) { throw "Revision mismatch for $($p.name)" }
    $changes = git -C $directory status --porcelain --untracked-files=no
    if ($LASTEXITCODE -ne 0 -or $changes) { throw "Tracked files changed in $directory" }
    [ordered]@{ name=$p.name; scope=$p.scope; configFile=$p.configFile; manifestFile=$p.manifestFile
               inherited=$p.inherited; type='path'; dir=$directory.Replace('\','/') }
}
$build = Join-Path $PSScriptRoot '.lake'
[System.IO.Directory]::CreateDirectory($build) | Out-Null
[ordered]@{ schemaVersion=$spec.version; packages=@($overrides) } | ConvertTo-Json -Depth 10 |
    Set-Content -Encoding utf8NoBOM -LiteralPath (Join-Path $build 'package-overrides.json')
Write-Output "Verified $($overrides.Count) package revisions."
