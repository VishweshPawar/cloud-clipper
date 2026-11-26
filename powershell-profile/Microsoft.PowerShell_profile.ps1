function cc {
  $gateway = "http://127.0.0.1:31415"
  $port = 8787
  $hr = "$env:USERPROFILE\.local\bin\headroom.exe"
  if (!(Test-Path $hr)) { $hr = "headroom" }
  $url = "http://127.0.0.1:$port/health"
  $up = $false
  try { Invoke-WebRequest $url -UseBasicParsing -TimeoutSec 2 | Out-Null; $up = $true } catch {}
  if (-not $up) {
    Write-Host "Starting Headroom (first time can take a minute or two)..."
    $env:HEADROOM_BEACON = "off"
    $env:ANTHROPIC_TARGET_API_URL = $gateway
    try { Start-Process $hr -ArgumentList "proxy","--port","$port","--anthropic-api-url",$gateway -WindowStyle Hidden } catch {}
    for ($i = 0; $i -lt 120; $i++) {
      Start-Sleep 1
      try { Invoke-WebRequest $url -UseBasicParsing -TimeoutSec 2 | Out-Null; $up = $true; break } catch {}
    }
  }
  if (-not $up) { Write-Host "Headroom did not start. Starting normal Claude Code instead."; claude @args; return }
  $env:ANTHROPIC_BASE_URL = "http://127.0.0.1:$port"
  claude @args
}

function cc {
  $gateway = "http://127.0.0.1:31415"
  $port = 8787
  $hr = "$env:USERPROFILE\.local\bin\headroom.exe"
  if (!(Test-Path $hr)) { $hr = "headroom" }
  $url = "http://127.0.0.1:$port/health"
  $up = $false
  try { Invoke-WebRequest $url -UseBasicParsing -TimeoutSec 2 | Out-Null; $up = $true } catch {}
  if (-not $up) {
    Write-Host "Starting Headroom (first time can take a minute or two)..."
    $env:HEADROOM_BEACON = "off"
    $env:ANTHROPIC_TARGET_API_URL = $gateway
    try { Start-Process $hr -ArgumentList "proxy","--port","$port","--anthropic-api-url",$gateway -WindowStyle Hidden } catch {}
    for ($i = 0; $i -lt 120; $i++) {
      Start-Sleep 1
      try { Invoke-WebRequest $url -UseBasicParsing -TimeoutSec 2 | Out-Null; $up = $true; break } catch {}
    }
  }
  if (-not $up) { Write-Host "Headroom did not start. Starting normal Claude Code instead."; claude @args; return }
  $sf = "$env:USERPROFILE\.claude\headroom-settings.json"
  try {
    $u = Get-Content "$env:USERPROFILE\.claude\settings.json" -Raw | ConvertFrom-Json
    $u.env.ANTHROPIC_BASE_URL = "http://127.0.0.1:$port"
    @{ env = $u.env } | ConvertTo-Json -Depth 5 | Set-Content $sf -Encoding ascii
  } catch { Write-Host "Could not prepare settings. Starting normal Claude Code instead."; claude @args; return }
  claude --settings $sf @args
}