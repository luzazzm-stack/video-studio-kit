#!/usr/bin/env bash
# video-studio-kit installer for macOS (Homebrew) and Debian/Ubuntu Linux (apt).
#
# Usage: bash setup/install.sh [--skip-chrome] [--skip-kokoro] [--skip-extra-tools]
#
# Every step is idempotent (skipped when already present) and prints one status line:
# OK / INSTALLED / FAILED (plus SKIPPED / WARN where that is the honest word).
# sudo is used only for apt on Linux. Re-running is safe.
set -u

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OS="$(uname -s)"
HF_VERSION="latest"
KOKORO_BASE="https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0"
KOKORO_DIR="$HOME/.cache/kokoro"
SKIP_CHROME=0
SKIP_KOKORO=0
SKIP_EXTRA=0
FAILED=0

for arg in "$@"; do
  case "$arg" in
    --skip-chrome) SKIP_CHROME=1 ;;
    --skip-kokoro) SKIP_KOKORO=1 ;;
    --skip-extra-tools) SKIP_EXTRA=1 ;;
    -h|--help) sed -n '2,8p' "${BASH_SOURCE[0]}"; exit 0 ;;
    *) echo "unknown option: $arg (use --skip-chrome / --skip-kokoro / --skip-extra-tools)"; exit 2 ;;
  esac
done

# ---------------------------------------------------------------- helpers

say()  { printf '%-10s%s\n' "$1" "$2"; }
ok()   { say OK "$*"; }
inst() { say INSTALLED "$*"; }
warn() { say WARN "$*"; }
skip() { say SKIPPED "$*"; }
fail() { say FAILED "$*"; FAILED=$((FAILED + 1)); }
have() { command -v "$1" >/dev/null 2>&1; }

add_path() { # prepend a folder to PATH for this run if it exists and is not already there
  [ -d "$1" ] || return 0
  case ":$PATH:" in *":$1:"*) ;; *) PATH="$1:$PATH"; export PATH ;; esac
}

node_ok() { # node >= 22.12
  have node || return 1
  local v maj rest min
  v="$(node -v 2>/dev/null)" || return 1
  v="${v#v}"; maj="${v%%.*}"; rest="${v#*.}"; min="${rest%%.*}"
  case "$maj$min" in ''|*[!0-9]*) return 1 ;; esac
  [ "$maj" -gt 22 ] && return 0
  [ "$maj" -eq 22 ] && [ "$min" -ge 12 ]
}

ffmpeg_major() { # prints the major version, or nothing for git/dev builds
  ffmpeg -version 2>/dev/null | sed -n '1s/^ffmpeg version [nN]*\([0-9][0-9]*\).*/\1/p'
}

ffmpeg_ok() { # ffmpeg + ffprobe present and major >= 6 (unparseable dev builds pass)
  have ffmpeg && have ffprobe || return 1
  local m
  m="$(ffmpeg_major)"
  [ -z "$m" ] && return 0
  [ "$m" -ge 6 ]
}

py_ok() { # some python >= 3.10 on PATH
  local c
  for c in python3.13 python3.12 python3.11 python3.10 python3 python; do
    if have "$c" && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' 2>/dev/null; then return 0; fi
  done
  return 1
}

# ---------------------------------------------------------------- macOS

setup_macos() {
  local b
  if ! have brew; then
    for b in /opt/homebrew/bin/brew /usr/local/bin/brew; do
      if [ -x "$b" ]; then eval "$("$b" shellenv)"; break; fi
    done
  fi
  if ! have brew; then
    fail "Homebrew missing - install it from https://brew.sh, then re-run this script"
    return
  fi

  if node_ok; then ok "Node.js >= 22.12 already present ($(node -v))"
  else
    if brew list node >/dev/null 2>&1; then brew upgrade node; else brew install node; fi
    if ! node_ok; then
      brew install node@22 && brew link --overwrite --force node@22
      add_path "$(brew --prefix node@22 2>/dev/null)/bin"
    fi
    if node_ok; then inst "Node.js ($(node -v))"; else fail "Node.js >= 22.12 not usable after brew install"; fi
  fi

  if ffmpeg_ok; then ok "ffmpeg + ffprobe already present"
  else
    brew install ffmpeg
    if ffmpeg_ok; then inst "ffmpeg + ffprobe"; else fail "ffmpeg >= 6 not usable after brew install"; fi
  fi

  if py_ok; then ok "Python >= 3.10 already present"
  else
    brew install python@3.12
    if py_ok; then inst "Python 3.12"; else fail "Python >= 3.10 not usable after brew install python@3.12"; fi
  fi

  if have uv; then ok "uv already present"
  else
    brew install uv
    if have uv; then inst "uv"; else fail "uv not usable after brew install"; fi
  fi

  if have git; then ok "git already present"
  else
    brew install git
    if have git; then inst "git"; else fail "git not usable after brew install"; fi
  fi

  if [ "$SKIP_CHROME" -eq 1 ]; then skip "Google Chrome (--skip-chrome)"
  elif [ -d "/Applications/Google Chrome.app" ] || [ -d "$HOME/Applications/Google Chrome.app" ]; then ok "Google Chrome already present"
  else
    brew install --cask google-chrome
    if [ -d "/Applications/Google Chrome.app" ]; then inst "Google Chrome"; else fail "Google Chrome install failed"; fi
  fi
}

# ---------------------------------------------------------------- Linux (Debian / Ubuntu)

SUDO=""
APT_UPDATED=0

apt_update_once() {
  [ "$APT_UPDATED" -eq 1 ] && return 0
  $SUDO apt-get update -y >/dev/null 2>&1 || warn "apt-get update reported errors (continuing)"
  APT_UPDATED=1
}

apt_install() {
  apt_update_once
  $SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y "$@"
}

pkg_installed() { # t64-renamed packages (Ubuntu 24.04) count too
  dpkg -s "$1" >/dev/null 2>&1 || dpkg -s "${1}t64" >/dev/null 2>&1
}

pkg_has_candidate() {
  local c
  c="$(apt-cache policy "$1" 2>/dev/null | sed -n 's/^ *Candidate: *//p')"
  [ -n "$c" ] && [ "$c" != "(none)" ]
}

install_node_nvm() {
  export NVM_DIR="${NVM_DIR:-$HOME/.nvm}"
  if [ ! -s "$NVM_DIR/nvm.sh" ]; then
    curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash
  fi
  [ -s "$NVM_DIR/nvm.sh" ] || return 1
  set +u   # nvm.sh is not safe under set -u
  # shellcheck disable=SC1091
  . "$NVM_DIR/nvm.sh" && nvm install 22 && nvm alias default 22 >/dev/null
  local rc=$?
  set -u
  return $rc
}

install_node_linux() {
  if [ -n "$SUDO" ] || [ "$(id -u)" -eq 0 ]; then
    if [ -n "$SUDO" ]; then
      curl -fsSL https://deb.nodesource.com/setup_22.x | $SUDO -E bash -
    else
      curl -fsSL https://deb.nodesource.com/setup_22.x | bash -
    fi
    apt_install nodejs
  fi
  node_ok || install_node_nvm   # NodeSource failed or no sudo: nvm needs no root
}

install_ffmpeg_static() { # apt on older Ubuntu/Debian ships ffmpeg < 6: use a static build in ~/.local/bin
  local arch tmp url
  case "$(uname -m)" in
    x86_64|amd64) arch=amd64 ;;
    aarch64|arm64) arch=arm64 ;;
    *) return 1 ;;
  esac
  url="https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-${arch}-static.tar.xz"
  tmp="$(mktemp -d)" || return 1
  mkdir -p "$HOME/.local/bin"
  if curl -fsSL -o "$tmp/ff.tar.xz" "$url" \
     && tar -xJf "$tmp/ff.tar.xz" -C "$tmp" --strip-components=1 --wildcards '*/ffmpeg' '*/ffprobe' \
     && install -m 0755 "$tmp/ffmpeg" "$tmp/ffprobe" "$HOME/.local/bin/"; then
    rm -rf "$tmp"
    add_path "$HOME/.local/bin"
    hash -r
    return 0
  fi
  rm -rf "$tmp"
  return 1
}

setup_linux() {
  if ! have apt-get; then
    fail "apt-get not found - this installer supports macOS and Debian/Ubuntu only"
    return
  fi
  if [ "$(id -u)" -ne 0 ]; then
    if have sudo; then SUDO="sudo"; else warn "not root and sudo not found - apt steps will fail; Node falls back to nvm"; fi
  fi

  # base packages (xz-utils is for the static ffmpeg fallback)
  local missing="" p
  for p in ffmpeg git python3 curl ca-certificates xz-utils; do
    pkg_installed "$p" || missing="$missing $p"
  done
  if [ -n "$missing" ]; then
    # shellcheck disable=SC2086
    apt_install $missing || warn "apt install of base packages reported errors:$missing"
  fi
  have git && ok "git present" || fail "git not found after apt install"
  have curl && ok "curl present" || fail "curl not found after apt install"

  if ffmpeg_ok; then ok "ffmpeg + ffprobe present (major $(ffmpeg_major))"
  elif install_ffmpeg_static && ffmpeg_ok; then inst "ffmpeg static build in ~/.local/bin (apt version is older than 6)"
  else fail "ffmpeg >= 6 not available (apt gave: $(ffmpeg_major 2>/dev/null)); install a static build from https://johnvansickle.com/ffmpeg/"
  fi

  if node_ok; then ok "Node.js >= 22.12 already present ($(node -v))"
  else
    install_node_linux
    if node_ok; then inst "Node.js ($(node -v))"; else fail "Node.js >= 22.12 not available (NodeSource and nvm both failed)"; fi
  fi

  if have uv; then ok "uv already present"
  else
    curl -LsSf https://astral.sh/uv/install.sh | sh
    add_path "$HOME/.local/bin"; add_path "$HOME/.cargo/bin"
    if have uv; then inst "uv"; else fail "uv not found after install (open a new shell and re-run)"; fi
  fi

  if py_ok; then ok "Python >= 3.10 already present"
  elif have uv && uv python install 3.12 >/dev/null 2>&1; then
    inst "Python 3.12 via uv (system python3 is older; scripts use 'uv run --python 3.12')"
  else fail "no Python >= 3.10 (try: uv python install 3.12)"
  fi

  # Chrome headless needs these system libraries
  local libs="libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libatspi2.0-0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libpango-1.0-0 libcairo2"
  if pkg_has_candidate libasound2t64; then libs="$libs libasound2t64"; else libs="$libs libasound2"; fi
  missing=""
  for p in $libs; do pkg_installed "$p" || missing="$missing $p"; done
  if [ -z "$missing" ]; then ok "Chrome headless system libraries present"
  else
    # shellcheck disable=SC2086
    if apt_install $missing; then inst "Chrome headless system libraries"
    else
      local bad=""
      for p in $missing; do apt_install "$p" >/dev/null 2>&1 || bad="$bad $p"; done
      if [ -z "$bad" ]; then inst "Chrome headless system libraries (one by one)"; else fail "could not install libraries:$bad"; fi
    fi
  fi

  if [ "$SKIP_CHROME" -eq 1 ]; then skip "Google Chrome (--skip-chrome)"
  elif have google-chrome || have google-chrome-stable || have chromium || have chromium-browser; then ok "Chrome / Chromium already present"
  else
    local tmp
    if [ "$(dpkg --print-architecture)" = "amd64" ]; then
      tmp="$(mktemp -d)"
      if curl -fsSL -o "$tmp/chrome.deb" https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && apt_install "$tmp/chrome.deb"; then
        inst "Google Chrome (stable .deb)"
      else
        fail "Google Chrome install failed"
      fi
      rm -rf "$tmp"
    else
      if apt_install chromium || apt_install chromium-browser; then inst "Chromium (no Google Chrome build for this CPU)"; else fail "Chromium install failed"; fi
    fi
  fi
}

# ---------------------------------------------------------------- shared steps

step_edge_tts() {
  if have edge-tts; then ok "edge-tts already on PATH"; return; fi
  if ! have uv; then fail "edge-tts: uv is missing"; return; fi
  uv tool install edge-tts
  add_path "$(uv tool dir --bin 2>/dev/null)"
  add_path "$HOME/.local/bin"
  uv tool update-shell >/dev/null 2>&1   # persist the PATH entry for new shells
  if have edge-tts; then inst "edge-tts (uv tool)"; else fail "edge-tts installed but not on PATH - open a new shell and re-run"; fi
}

file_size() { local n; n="$({ wc -c < "$1"; } 2>/dev/null | tr -d ' ')"; echo "${n:-0}"; }

get_kokoro_file() { # name size-hint
  local name="$1" hint="$2" dest="$KOKORO_DIR/$1" sz
  sz="$(file_size "$dest")"
  if [ -f "$dest" ] && [ "${sz:-0}" -gt 20971520 ]; then ok "Kokoro $name already present"; return; fi
  if ! have curl; then fail "Kokoro $name: curl not found"; return; fi
  mkdir -p "$KOKORO_DIR"
  local url="$KOKORO_BASE/$name" want have try okk=0
  # expected size from the server, so a cut-off download is never accepted as complete
  want="$(curl -sIL "$url" 2>/dev/null | tr -d '\r' | awk 'tolower($1)=="content-length:"{v=$2} END{print v+0}')"
  echo "          downloading $name (~$hint, resumes if the connection drops) ..."
  for try in 1 2 3 4 5 6; do
    curl -L -C - --retry 3 --retry-delay 2 --fail -sS -o "$dest.part" "$url"; rc=$?
    have="$(file_size "$dest.part")"; have="${have:-0}"
    if [ "${want:-0}" -gt 0 ]; then [ "$have" -eq "$want" ] && okk=1
    else [ "$rc" -eq 0 ] && [ "$have" -gt 20971520 ] && okk=1; fi
    [ "$okk" -eq 1 ] && break
    [ "${want:-0}" -gt 0 ] && [ "$have" -gt "$want" ] && rm -f "$dest.part"
    [ "$try" -lt 6 ] && { echo "          retry $try/5 ($((have/1048576)) MB so far) ..."; sleep 3; }
  done
  if [ "$okk" -eq 1 ]; then
    mv -f "$dest.part" "$dest"
    inst "Kokoro $name"
  else
    fail "Kokoro $name download incomplete (re-run: it continues where it stopped)"
  fi
}

step_kokoro() {
  if [ "$SKIP_KOKORO" -eq 1 ]; then skip "Kokoro model files (--skip-kokoro)"; return; fi
  get_kokoro_file kokoro-v1.0.onnx "310 MB"
  get_kokoro_file voices-v1.0.bin "27 MB"
}

step_playwright() {
  local tools="$KIT/tools"
  if [ -f "$tools/node_modules/playwright-core/package.json" ]; then ok "playwright-core already in tools/node_modules"; return; fi
  if ! have npm; then fail "playwright-core: npm not found (Node.js missing?)"; return; fi
  mkdir -p "$tools"
  [ -f "$tools/package.json" ] || printf '{"private":true}\n' > "$tools/package.json"
  npm install --prefix "$tools" playwright-core@latest
  if [ -f "$tools/node_modules/playwright-core/package.json" ]; then inst "playwright-core@latest (tools/node_modules)"
  else fail "playwright-core npm install failed"; fi
}

step_python_deps() {
  if ! have uv; then fail "python deps: uv is missing"; return; fi
  echo "          caching Python packages (first run downloads a few hundred MB) ..."
  if uv run -q --python 3.12 --no-project --with numpy --with soundfile --with scipy --with pyloudnorm --with librosa --with faster-whisper --with kokoro-onnx --with pillow --with playwright --with requests --with matplotlib --with opencv-python-headless python -c "print('py deps ok')"; then
    ok "Python deps cached by uv (numpy soundfile scipy pyloudnorm librosa faster-whisper kokoro-onnx pillow playwright)"
  else
    fail "Python deps pre-cache failed (check the error above, then re-run)"
  fi
}

step_extra_tools() {
  if [ "$SKIP_EXTRA" = 1 ]; then skip "crv and earshot (--skip-extra-tools)"; return; fi
  if ! have uv; then fail "extra tools: uv is missing"; return; fi
  uv run -q --python 3.12 --no-project python "$KIT/setup/tools.py" || warn "an extra tool failed (see above); the kit still works without it"
}

step_hyperframes() {
  local rc line
  case "${SHELL:-}" in *zsh*) rc="$HOME/.zshrc" ;; *) if [ "$OS" = "Darwin" ]; then rc="$HOME/.zshrc"; else rc="$HOME/.bashrc"; fi ;; esac
  line='export HYPERFRAMES_NO_TELEMETRY=1'
  if grep -qs 'HYPERFRAMES_NO_TELEMETRY' "$rc"; then ok "HYPERFRAMES_NO_TELEMETRY already in $rc"
  else
    printf '\n# video-studio-kit: turn off HyperFrames telemetry\n%s\n' "$line" >> "$rc"
    inst "HYPERFRAMES_NO_TELEMETRY=1 appended to $rc (new shells pick it up)"
  fi
  export HYPERFRAMES_NO_TELEMETRY=1
  if ! have npx; then fail "hyperframes: npx not found (Node.js missing?)"; return; fi
  if npx --yes "hyperframes@$HF_VERSION" telemetry disable >/dev/null 2>&1; then ok "hyperframes@$HF_VERSION telemetry disabled"
  else warn "hyperframes telemetry disable returned an error"; fi
  echo "          running hyperframes doctor (first run downloads the package) ..."
  npx --yes "hyperframes@$HF_VERSION" doctor 2>&1 | tail -n 20 | sed 's/^/          /'
  if [ "${PIPESTATUS[0]}" -eq 0 ]; then ok "hyperframes@$HF_VERSION doctor passed"
  else warn "hyperframes doctor reported items (optional ones may be missing - see output above)"; fi
}

N_OK=0; N_LINKED=0; N_REPLACED=0; N_SKIPPED=0; N_FAILED=0

link_skill() { # name source root ; never overwrites real folders or links to other places
  local name="$1" src="$2" root="$3" dest cur
  dest="$root/$name"
  mkdir -p "$root" || { N_FAILED=$((N_FAILED + 1)); return; }
  if [ -L "$dest" ]; then
    cur="$(readlink "$dest")"
    if [ "$cur" = "$src" ]; then N_OK=$((N_OK + 1)); return; fi
    # replace only links to an older copy of this kit, or dangling links (nothing to lose)
    case "$cur" in
      *video-studio-kit*) ;;
      *) if [ -e "$dest" ]; then echo "SKIPPED (existing skill kept): $dest"; N_SKIPPED=$((N_SKIPPED + 1)); return; fi ;;
    esac
    if ln -sfn "$src" "$dest"; then N_REPLACED=$((N_REPLACED + 1)); else N_FAILED=$((N_FAILED + 1)); fi
  elif [ -e "$dest" ]; then
    echo "SKIPPED (existing skill kept): $dest"; N_SKIPPED=$((N_SKIPPED + 1))
  else
    if ln -sfn "$src" "$dest"; then N_LINKED=$((N_LINKED + 1)); else N_FAILED=$((N_FAILED + 1)); fi
  fi
}

step_download_skills() { # newest version of the skills in sources.json -> ~/.video-studio-kit/skills
  if ! have git; then fail "skills download: git is missing"; return; fi
  local rc=1
  if py_ok && have python3; then python3 "$KIT/setup/skills.py"; rc=$?
  elif have uv; then uv run -q --python 3.12 --no-project python "$KIT/setup/skills.py"; rc=$?; fi
  if [ "$rc" -eq 0 ]; then ok "skills downloaded (run again any time to update)"; else fail "some skills could not be downloaded (see above); re-run this script"; fi
}

step_skills() {
  local label root d msg
  for label in "Claude Code|$HOME/.claude/skills" "opencode|$HOME/.config/opencode/skills"; do
    root="${label#*|}"; label="${label%%|*}"
    N_OK=0; N_LINKED=0; N_REPLACED=0; N_SKIPPED=0; N_FAILED=0
    link_skill "video-studio-kit" "$KIT" "$root"
    for d in "$KIT"/skills/*/ "$HOME"/.video-studio-kit/skills/*/; do
      [ -d "$d" ] || continue
      link_skill "$(basename "$d")" "${d%/}" "$root"
    done
    msg="$label skills ($root): $N_LINKED linked, $N_OK already linked, $N_REPLACED replaced old link, $N_SKIPPED existing kept"
    if [ "$N_FAILED" -gt 0 ]; then fail "$msg, $N_FAILED failed"
    elif [ "$N_LINKED" -gt 0 ] || [ "$N_REPLACED" -gt 0 ]; then inst "$msg"
    else ok "$msg"; fi
  done
}

step_commands() { # /video and /video-help slash commands for Claude Code and opencode (copied)
  local oc="$HOME/.config/opencode/command" t name dest f
  [ ! -d "$oc" ] && [ -d "$HOME/.config/opencode/commands" ] && oc="$HOME/.config/opencode/commands"
  for t in "Claude Code|$HOME/.claude/commands" "opencode|$oc"; do
    name="${t%%|*}"; dest="${t#*|}"; mkdir -p "$dest"
    for f in "$KIT"/commands/*.md; do
      if [ -f "$dest/$(basename "$f")" ] && ! grep -q video-studio-kit "$dest/$(basename "$f")"; then
        skip "$name /$(basename "$f" .md): a different command with this name exists, kept it"; continue
      fi
      cp -f "$f" "$dest/"
    done
    inst "$name slash commands /video and /video-help in $dest"
  done
}

step_keys_folder() {
  local keys="$HOME/.video-studio-kit/keys"
  mkdir -p "$keys"
  if [ -f "$keys/README.txt" ]; then ok "keys folder ready: $keys"; return; fi
  cat > "$keys/README.txt" <<'EOF'
Optional API keys for video-studio-kit. Each key is a one-line text file with only the key in it:

  gemini.txt       Gemini key (paid)
  gemini2.txt      Gemini key (free tier)
  nvidia.txt       NVIDIA build.nvidia.com key
  openrouter.txt   OpenRouter key (about 35 AI video models, paid per clip)
  fal.txt          fal.ai key (AI video models, paid per clip)

Never commit these files or paste them into chats.
EOF
  inst "keys folder created: $keys"
}

# ---------------------------------------------------------------- run

echo "video-studio-kit installer - kit folder: $KIT"
echo
case "$OS" in
  Darwin) setup_macos ;;
  Linux)  setup_linux ;;
  *) fail "unsupported OS: $OS (use setup/install.ps1 on Windows)" ;;
esac
add_path "$HOME/.local/bin"
add_path "$HOME/.cargo/bin"

step_edge_tts
step_kokoro
step_playwright
step_python_deps
step_extra_tools
step_hyperframes
step_download_skills
step_skills
step_commands
step_keys_folder

echo
[ "$FAILED" -gt 0 ] && echo "$FAILED step(s) FAILED - see the lines above. Re-running this script is safe."

# Final health check; its exit code becomes ours.
PY=""
for c in python3.12 python3 python; do
  if have "$c"; then PY="$c"; break; fi
done
if [ -n "$PY" ]; then
  "$PY" "$KIT/setup/doctor.py"
  exit $?
fi
if have uv; then
  uv run --python 3.12 --no-project python "$KIT/setup/doctor.py"
  exit $?
fi
fail "no Python found to run setup/doctor.py"
exit 1
