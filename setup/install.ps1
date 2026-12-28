<#
  video-studio-kit installer for Windows (PowerShell 5.1 or newer).

  Run:  powershell -NoProfile -ExecutionPolicy Bypass -File setup\install.ps1 [-SkipChrome] [-SkipKokoro] [-SkipExtraTools]

  Every step is idempotent (skipped when already present) and prints one status line:
  OK / INSTALLED / FAILED (plus SKIPPED / WARN where that is the honest word).
  No admin rights needed except whatever winget itself asks for.
#>
param(
  [switch]$SkipChrome,
  [switch]$SkipKokoro,
  [switch]$SkipExtraTools
)

$ErrorActionPreference = 'Continue'
$ProgressPreference = 'SilentlyContinue'

$here = $PSScriptRoot
if (-not $here) { $here = Split-Path -Parent $MyInvocation.MyCommand.Path }
$Kit = (Resolve-Path -LiteralPath (Join-Path $here '..')).Path

$script:Failed = 0
$HfVersion = 'latest'
$KokoroBase = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'

# ---------------------------------------------------------------- helpers

function Write-Step {
  param([string]$Status, [string]$Message)
  $color = 'Gray'
  if ($Status -eq 'OK') { $color = 'Green' }
  elseif ($Status -eq 'INSTALLED') { $color = 'Cyan' }
  elseif ($Status -eq 'FAILED') { $color = 'Red'; $script:Failed++ }
  elseif ($Status -eq 'SKIPPED' -or $Status -eq 'WARN') { $color = 'Yellow' }
  Write-Host ('{0,-10}{1}' -f $Status, $Message) -ForegroundColor $color
}

function Test-Cmd {
  param([string]$Name)
  return [bool](Get-Command $Name -CommandType Application -ErrorAction SilentlyContinue)
}

# Merge Machine + User PATH into this session (keeps what is already there).
function Update-SessionPath {
  $seen = @{}
  $parts = New-Object System.Collections.ArrayList
  $all = @($env:Path -split ';') + @([Environment]::GetEnvironmentVariable('Path', 'Machine') -split ';') + @([Environment]::GetEnvironmentVariable('Path', 'User') -split ';')
  foreach ($p in $all) {
    if (-not $p) { continue }
    $k = $p.TrimEnd('\').ToLowerInvariant()
    if (-not $seen.ContainsKey($k)) { $seen[$k] = $true; [void]$parts.Add($p) }
  }
  $env:Path = ($parts -join ';')
  $localBin = Join-Path (Join-Path $HOME '.local') 'bin'
  if ((Test-Path -LiteralPath $localBin) -and (($env:Path -split ';') -notcontains $localBin)) { $env:Path = $env:Path + ';' + $localBin }
}

function Test-NodeOk {
  if (-not (Test-Cmd 'node')) { return $false }
  $v = & node -v 2>$null
  if ("$v" -match '^v(\d+)\.(\d+)') {
    $maj = [int]$Matches[1]; $min = [int]$Matches[2]
    return ($maj -gt 22 -or ($maj -eq 22 -and $min -ge 12))
  }
  return $false
}

# Returns the command (as an array) of a working Python >= 3.10, or $null. Ignores the Microsoft Store stub.
function Get-PythonCmd {
  $cands = @(@('python'), @('py', '-3.12'), @('py', '-3'))
  foreach ($c in $cands) {
    if (-not (Test-Cmd $c[0])) { continue }
    $rest = @()
    if ($c.Count -gt 1) { $rest = $c[1..($c.Count - 1)] }
    & $c[0] @rest -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" 2>$null | Out-Null
    if ($LASTEXITCODE -eq 0) { return ,$c }   # leading comma: keep it an array (a bare 'return $c' unrolls @('python') into a string)
  }
  return $null
}

# ffmpeg + ffprobe present and major version >= 6 (unparseable git/dev builds pass, like install.sh's ffmpeg_ok).
function Test-FfmpegOk {
  if (-not ((Test-Cmd 'ffmpeg') -and (Test-Cmd 'ffprobe'))) { return $false }
  $first = (& ffmpeg -version 2>$null | Select-Object -First 1)
  if ("$first" -match '^ffmpeg version [nN]*(\d+)') { return ([int]$Matches[1] -ge 6) }
  return $true
}

function Test-Chrome {
  $roots = @($env:ProgramFiles, ${env:ProgramFiles(x86)}, $env:LOCALAPPDATA)
  foreach ($r in $roots) {
    if (-not $r) { continue }
    $p = Join-Path (Join-Path (Join-Path (Join-Path $r 'Google') 'Chrome') 'Application') 'chrome.exe'
    if (Test-Path -LiteralPath $p) { return $true }
  }
  return $false
}

function Invoke-WingetInstall {
  param([string]$Id, [string]$Verb = 'install')
  & winget $Verb --id $Id -e --accept-source-agreements --accept-package-agreements | Out-Host
  $code = $LASTEXITCODE
  Update-SessionPath
  return $code
}

function Confirm-Tool {
  param([string]$Label, [string]$Id, [scriptblock]$Test, [string]$Verb = 'install')
  if (& $Test) { Write-Step 'OK' "$Label already present"; return }
  if (-not $script:HaveWinget) {
    Write-Step 'FAILED' "$Label missing and winget not found (install 'App Installer' from the Microsoft Store, then re-run)"
    return
  }
  $code = Invoke-WingetInstall -Id $Id -Verb $Verb
  if ($Verb -eq 'upgrade' -and (($code -ne 0) -or -not (& $Test))) {
    # upgrade fails for installs winget does not manage (nvm, MSI, portable): fall back to a fresh install
    Write-Step 'WARN' "$Label upgrade did not work - trying winget install"
    [void](Invoke-WingetInstall -Id $Id -Verb 'install')
  }
  if (& $Test) { Write-Step 'INSTALLED' "$Label ($Id)" }
  else { Write-Step 'FAILED' "$Label ($Id) installed but not usable yet - open a new terminal and re-run" }
}

# ---------------------------------------------------------------- steps

function Step-Winget {
  $script:HaveWinget = Test-Cmd 'winget'
  Update-SessionPath
  if (-not $script:HaveWinget) { Write-Step 'WARN' 'winget not found - missing tools below cannot be installed automatically' }

  $nodeVerb = 'install'
  if (Test-Cmd 'node') {   # old Node present: upgrade (Confirm-Tool falls back to install if that fails)
    $nodeVerb = 'upgrade'
    if ($script:HaveWinget) {
      & winget list --id OpenJS.NodeJS.LTS -e --accept-source-agreements 2>$null | Out-Null
      if ($LASTEXITCODE -ne 0) { $nodeVerb = 'install' }   # Node came from nvm/MSI, winget does not manage it
    }
  }
  $ffVerb = 'install'
  if (Test-Cmd 'ffmpeg') { $ffVerb = 'upgrade' }   # old ffmpeg present (< 6): upgrade, falls back to install
  Confirm-Tool -Label 'Node.js >= 22.12' -Id 'OpenJS.NodeJS.LTS' -Test { Test-NodeOk } -Verb $nodeVerb
  Confirm-Tool -Label 'ffmpeg >= 6 + ffprobe' -Id 'Gyan.FFmpeg' -Test { Test-FfmpegOk } -Verb $ffVerb
  Confirm-Tool -Label 'Python >= 3.10' -Id 'Python.Python.3.12' -Test { $null -ne (Get-PythonCmd) }
  Confirm-Tool -Label 'uv' -Id 'astral-sh.uv' -Test { Test-Cmd 'uv' }
  Confirm-Tool -Label 'Git' -Id 'Git.Git' -Test { Test-Cmd 'git' }
  if ($SkipChrome) { Write-Step 'SKIPPED' 'Google Chrome (-SkipChrome)' }
  else { Confirm-Tool -Label 'Google Chrome' -Id 'Google.Chrome' -Test { Test-Chrome } }
}

function Step-EdgeTts {
  if (Test-Cmd 'edge-tts') { Write-Step 'OK' 'edge-tts already on PATH'; return }
  if (-not (Test-Cmd 'uv')) { Write-Step 'FAILED' 'edge-tts: uv is missing'; return }
  & uv tool install edge-tts | Out-Host
  $bin = "$(& uv tool dir --bin 2>$null)".Trim()
  if (-not $bin) { $bin = Join-Path (Join-Path $HOME '.local') 'bin' }
  if (($env:Path -split ';') -notcontains $bin) { $env:Path = $bin + ';' + $env:Path }
  $userPath = [Environment]::GetEnvironmentVariable('Path', 'User')
  if (($userPath -split ';') -notcontains $bin) { & uv tool update-shell 2>$null | Out-Null }   # persist for new terminals
  if (Test-Cmd 'edge-tts') { Write-Step 'INSTALLED' 'edge-tts (uv tool)' }
  else { Write-Step 'FAILED' 'edge-tts installed but not on PATH - open a new terminal and re-run' }
}

function Get-KokoroFile {
  param([string]$Name, [string]$SizeHint)
  $dir = Join-Path (Join-Path $HOME '.cache') 'kokoro'
  $dest = Join-Path $dir $Name
  if ((Test-Path -LiteralPath $dest) -and ((Get-Item -LiteralPath $dest).Length -gt 20MB)) { Write-Step 'OK' "Kokoro $Name already present"; return }
  if (-not (Test-Cmd 'curl.exe')) { Write-Step 'FAILED' "Kokoro ${Name}: curl.exe not found"; return }
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  $part = "$dest.part"
  $url = $KokoroBase + $Name
  # Expected size from the server, so a cut-off download is never accepted as complete.
  $want = 0
  $head = & curl.exe -sIL $url 2>$null
  foreach ($line in $head) { if ($line -match '^(?i)content-length:\s*(\d+)') { $want = [int64]$Matches[1] } }
  Write-Host "          downloading $Name (~$SizeHint, resumes if the connection drops) ..."
  $ok = $false
  for ($try = 1; $try -le 6 -and -not $ok; $try++) {
    # -C - continues a broken .part file instead of starting again
    & curl.exe -L -C - --retry 3 --retry-delay 2 --fail -sS -o $part $url
    $have = 0; if (Test-Path -LiteralPath $part) { $have = (Get-Item -LiteralPath $part).Length }
    if ($want -gt 0) { $ok = ($have -eq $want) } else { $ok = (($LASTEXITCODE -eq 0) -and ($have -gt 20MB)) }
    if (-not $ok) { if ($want -gt 0 -and $have -gt $want) { Remove-Item -LiteralPath $part -Force }; if ($try -lt 6) { Write-Host "          retry $try/5 ($([math]::Round($have/1MB,1)) MB so far) ..."; Start-Sleep -Seconds 3 } }
  }
  if ($ok) {
    Move-Item -LiteralPath $part -Destination $dest -Force
    Write-Step 'INSTALLED' "Kokoro $Name"
  } else {
    Write-Step 'FAILED' "Kokoro $Name download incomplete (re-run: it continues where it stopped)"
  }
}

function Step-Kokoro {
  if ($SkipKokoro) { Write-Step 'SKIPPED' 'Kokoro model files (-SkipKokoro)'; return }
  Get-KokoroFile -Name 'kokoro-v1.0.onnx' -SizeHint '310 MB'
  Get-KokoroFile -Name 'voices-v1.0.bin' -SizeHint '27 MB'
}

function Step-Playwright {
  $tools = Join-Path $Kit 'tools'
  $mod = Join-Path (Join-Path $tools 'node_modules') 'playwright-core'
  if (Test-Path -LiteralPath (Join-Path $mod 'package.json')) { Write-Step 'OK' 'playwright-core already in tools\node_modules'; return }
  if (-not (Test-Cmd 'npm.cmd')) { Write-Step 'FAILED' 'playwright-core: npm not found (Node.js missing?)'; return }
  New-Item -ItemType Directory -Force -Path $tools | Out-Null
  $pj = Join-Path $tools 'package.json'
  if (-not (Test-Path -LiteralPath $pj)) { Set-Content -LiteralPath $pj -Value '{"private":true}' -Encoding ASCII }
  & npm.cmd install --prefix $tools playwright-core@latest | Out-Host
  if (Test-Path -LiteralPath (Join-Path $mod 'package.json')) { Write-Step 'INSTALLED' 'playwright-core@latest (tools\node_modules)' }
  else { Write-Step 'FAILED' 'playwright-core npm install failed' }
}

function Step-PythonDeps {
  if (-not (Test-Cmd 'uv')) { Write-Step 'FAILED' 'python deps: uv is missing'; return }
  Write-Host '          caching Python packages (first run downloads a few hundred MB) ...'
  & uv run -q --python 3.12 --no-project --with numpy --with soundfile --with scipy --with pyloudnorm --with librosa --with faster-whisper --with kokoro-onnx --with pillow --with playwright --with requests --with matplotlib --with opencv-python-headless python -c "print('py deps ok')" | Out-Host
  if ($LASTEXITCODE -eq 0) { Write-Step 'OK' 'Python deps cached by uv (numpy soundfile scipy pyloudnorm librosa faster-whisper kokoro-onnx pillow playwright)' }
  else { Write-Step 'FAILED' 'Python deps pre-cache failed (check the error above, then re-run)' }
}

function Step-ExtraTools {
  if ($SkipExtraTools) { Write-Step 'SKIPPED' 'crv and earshot (-SkipExtraTools)'; return }
  if (-not (Test-Cmd 'uv')) { Write-Step 'FAILED' 'extra tools: uv is missing'; return }
  & uv run -q --python 3.12 --no-project python (Join-Path $here 'tools.py') | Out-Host
  if ($LASTEXITCODE -ne 0) { Write-Step 'WARN' 'an extra tool failed (see above); the kit still works without it' }
}

function Step-HyperFrames {
  $cur = [Environment]::GetEnvironmentVariable('HYPERFRAMES_NO_TELEMETRY', 'User')
  if ($cur -eq '1') { Write-Step 'OK' 'HYPERFRAMES_NO_TELEMETRY already set (user)' }
  else {
    [Environment]::SetEnvironmentVariable('HYPERFRAMES_NO_TELEMETRY', '1', 'User')
    Write-Step 'INSTALLED' 'HYPERFRAMES_NO_TELEMETRY=1 (user env var; new terminals pick it up)'
  }
  $env:HYPERFRAMES_NO_TELEMETRY = '1'
  if (-not (Test-Cmd 'npx.cmd')) { Write-Step 'FAILED' 'hyperframes: npx not found (Node.js missing?)'; return }
  $t = cmd /c "npx.cmd --yes hyperframes@$HfVersion telemetry disable 2>&1"
  if ($LASTEXITCODE -eq 0) { Write-Step 'OK' "hyperframes@$HfVersion telemetry disabled" }
  else { Write-Step 'WARN' "hyperframes telemetry disable returned an error: $(@($t | Select-Object -Last 1) -join ' ')" }
  Write-Host "          running hyperframes doctor (first run downloads the package) ..."
  $out = cmd /c "npx.cmd --yes hyperframes@$HfVersion doctor 2>&1"
  $code = $LASTEXITCODE
  @($out | Select-Object -Last 20) | ForEach-Object { Write-Host "          $_" }
  if ($code -eq 0) { Write-Step 'OK' "hyperframes@$HfVersion doctor passed" }
  else { Write-Step 'WARN' "hyperframes doctor exited $code (optional items may be missing - see output above)" }
}

function Test-SamePath {
  param([string]$A, [string]$B)
  try { return ([IO.Path]::GetFullPath($A).TrimEnd('\') -ieq [IO.Path]::GetFullPath($B).TrimEnd('\')) }
  catch { return $false }
}

# Link one skill folder. Returns: ok | linked | replaced | skipped | failed.
# Real folders and junctions that point somewhere else are never touched.
function Set-SkillLink {
  param([string]$Name, [string]$Source, [string]$Root)
  $dest = Join-Path $Root $Name
  $di = New-Object System.IO.DirectoryInfo $dest
  $present = $di.Exists -or [System.IO.File]::Exists($dest)
  $replaced = $false
  if ($present) {
    $gi = Get-Item -LiteralPath $dest -Force -ErrorAction SilentlyContinue
    $isLink = $false
    $target = ''
    if ($gi -and (($gi.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0)) {
      $isLink = $true
      $t = @($gi.Target)[0]
      if ($t) { $target = ("$t" -replace '^\\\?\?\\', '') -replace '^\\\\\?\\', '' }
    }
    if (-not $isLink) {
      Write-Host "SKIPPED (existing skill kept): $dest" -ForegroundColor Yellow
      return 'skipped'
    }
    if (Test-SamePath $target $Source) { return 'ok' }
    # Replace only links to an older copy of this kit, or dangling links (nothing to lose).
    $dangling = (-not $target) -or (-not (Test-Path -LiteralPath $target))
    if (($target -match 'video-studio-kit') -or $dangling) {
      try { [System.IO.Directory]::Delete($dest) } catch {
        Write-Step 'FAILED' "could not remove old link ${dest}: $($_.Exception.Message)"
        return 'failed'
      }
      $replaced = $true
    } else {
      Write-Host "SKIPPED (existing skill kept): $dest" -ForegroundColor Yellow
      return 'skipped'
    }
  }
  try {
    New-Item -ItemType Directory -Force -Path $Root | Out-Null
    New-Item -ItemType Junction -Path $dest -Target $Source -ErrorAction Stop | Out-Null
  } catch {
    Write-Step 'FAILED' "link $dest -> ${Source}: $($_.Exception.Message)"
    return 'failed'
  }
  if ($replaced) { return 'replaced' }
  return 'linked'
}

function Step-DownloadSkills {
  # newest version of the skills in sources.json -> ~\.video-studio-kit\skills
  if (-not (Test-Cmd 'git')) { Write-Step 'FAILED' 'skills download: git is missing (open a new terminal and re-run)'; return }
  if (-not (Test-Cmd 'uv')) { Write-Step 'FAILED' 'skills download: uv is missing'; return }
  & uv run -q --python 3.12 --no-project python (Join-Path $here 'skills.py') | Out-Host
  if ($LASTEXITCODE -eq 0) { Write-Step 'OK' 'skills downloaded (run again any time to update)' }
  else { Write-Step 'FAILED' 'some skills could not be downloaded (see above); re-run this script' }
}

function Step-Skills {
  $targets = @(
    @{ Label = 'Claude Code'; Root = (Join-Path (Join-Path $HOME '.claude') 'skills') },
    @{ Label = 'opencode'; Root = (Join-Path (Join-Path (Join-Path $HOME '.config') 'opencode') 'skills') }
  )
  $items = @(@{ Name = 'video-studio-kit'; Src = $Kit })
  foreach ($skillsDir in @((Join-Path $Kit 'skills'), (Join-Path (Join-Path $HOME '.video-studio-kit') 'skills'))) {
    if (Test-Path -LiteralPath $skillsDir) {
      foreach ($d in (Get-ChildItem -LiteralPath $skillsDir -Directory)) { $items += @{ Name = $d.Name; Src = $d.FullName } }
    }
  }
  foreach ($t in $targets) {
    $n = @{ ok = 0; linked = 0; replaced = 0; skipped = 0; failed = 0 }
    foreach ($i in $items) {
      $r = Set-SkillLink -Name $i.Name -Source $i.Src -Root $t.Root
      $n[$r]++
    }
    $msg = '{0} skills ({1}): {2} linked, {3} already linked, {4} replaced old link, {5} existing kept' -f $t.Label, $t.Root, $n.linked, $n.ok, $n.replaced, $n.skipped
    if ($n.failed -gt 0) { Write-Step 'FAILED' "$msg, $($n.failed) failed" }
    elseif ($n.linked -gt 0 -or $n.replaced -gt 0) { Write-Step 'INSTALLED' $msg }
    else { Write-Step 'OK' $msg }
  }
}

function Step-Commands {
  # Adds the /video and /video-help slash commands to Claude Code and opencode (copies, so they work in any setup).
  $src = Join-Path $Kit 'commands'
  $oc = Join-Path (Join-Path $HOME '.config') 'opencode'
  $ocDir = Join-Path $oc 'command'
  if ((-not (Test-Path -LiteralPath $ocDir)) -and (Test-Path -LiteralPath (Join-Path $oc 'commands'))) { $ocDir = Join-Path $oc 'commands' }
  $targets = @(@('Claude Code', (Join-Path (Join-Path $HOME '.claude') 'commands')), @('opencode', $ocDir))
  foreach ($t in $targets) {
    New-Item -ItemType Directory -Force -Path $t[1] | Out-Null
    foreach ($f in @(Get-ChildItem -LiteralPath $src -Filter '*.md')) {
      $dest = Join-Path $t[1] $f.Name
      if (Test-Path -LiteralPath $dest) {
        $old = Get-Content -LiteralPath $dest -Raw
        if ($old -notmatch 'video-studio-kit') { Write-Step 'SKIPPED' "$($t[0]) /$($f.BaseName): a different command with this name exists, kept it"; continue }
      }
      Copy-Item -LiteralPath $f.FullName -Destination $dest -Force
    }
    Write-Step 'INSTALLED' "$($t[0]) slash commands /video and /video-help in $($t[1])"
  }
}

function Step-KeysFolder {
  $keys = Join-Path (Join-Path $HOME '.video-studio-kit') 'keys'
  New-Item -ItemType Directory -Force -Path $keys | Out-Null
  $readme = Join-Path $keys 'README.txt'
  if (Test-Path -LiteralPath $readme) { Write-Step 'OK' "keys folder ready: $keys"; return }
  $text = @'
Optional API keys for video-studio-kit. Each key is a one-line text file with only the key in it:

  gemini.txt       Gemini key (paid)
  gemini2.txt      Gemini key (free tier)
  nvidia.txt       NVIDIA build.nvidia.com key
  openrouter.txt   OpenRouter key (about 35 AI video models, paid per clip)
  fal.txt          fal.ai key (AI video models, paid per clip)

Never commit these files or paste them into chats.
'@
  Set-Content -LiteralPath $readme -Value $text -Encoding ASCII
  Write-Step 'INSTALLED' "keys folder created: $keys"
}

# ---------------------------------------------------------------- run

Write-Host "video-studio-kit installer - kit folder: $Kit"
Write-Host ''
Step-Winget
Step-EdgeTts
Step-Kokoro
Step-Playwright
Step-PythonDeps
Step-ExtraTools
Step-HyperFrames
Step-DownloadSkills
Step-Skills
Step-Commands
Step-KeysFolder
Update-SessionPath

Write-Host ''
if ($script:Failed -gt 0) { Write-Host "$($script:Failed) step(s) FAILED - see the lines above. Re-running this script is safe." -ForegroundColor Red }

# Final health check; its exit code becomes ours.
$doctor = Join-Path (Join-Path $Kit 'setup') 'doctor.py'
$py = Get-PythonCmd   # NOT @(Get-PythonCmd): that would nest the array and make $py[0] an array
if ($py) {
  $rest = @()
  if ($py.Count -gt 1) { $rest = $py[1..($py.Count - 1)] }
  & $py[0] @rest $doctor
  exit $LASTEXITCODE
}
if (Test-Cmd 'uv') {
  & uv run --python 3.12 --no-project python $doctor
  exit $LASTEXITCODE
}
Write-Step 'FAILED' 'no Python found to run setup\doctor.py'
exit 1
