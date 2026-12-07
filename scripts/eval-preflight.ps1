param(
    [string]$ProjectRoot = "V:\BMADSREERAG\MyProjectA",
    [string]$TomlPath = "V:\BMADSREERAG\MyProjectA\_bmad\custom\bmad-eval.user.toml"
)

if (-not (Test-Path $TomlPath)) {
    throw "Missing eval harness config: $TomlPath"
}

$raw = Get-Content $TomlPath -Raw
$m = [regex]::Match($raw, '(?ms)^command\s*=\s*\[(.*?)\]')
if (-not $m.Success) {
    throw "Could not parse command array from $TomlPath"
}

$tokens = [regex]::Matches($m.Groups[1].Value, '"([^"]*)"') | ForEach-Object { $_.Groups[1].Value }
if ($tokens.Count -lt 1) {
    throw "No executable found in command array in $TomlPath"
}

$exe = $tokens[0]
if (-not (Test-Path $exe)) {
    throw "Stale claude.exe path in $TomlPath : $exe"
}

$probe = & $exe -p "Reply with OK" --model sonnet --output-format stream-json --verbose --dangerously-skip-permissions 2>&1 | Out-String
if ($LASTEXITCODE -ne 0 -or $probe -match '"is_error"\s*:\s*true') {
    throw "CLI auth or quota check failed for $exe. Run '$exe' in a trusted folder (such as V:\BMADSREERAG\bmad-aea) and execute /login, then /exit."
}

"Pre-flight OK: $exe is present and authenticated."
