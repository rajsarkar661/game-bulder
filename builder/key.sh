#!/usr/bin/env bash
set -euo pipefail
umask 077
die() { echo "::error::$*" >&2; exit 1; }
repo="repos/$GITHUB_REPOSITORY"
[[ "$(gh api "$repo" --jq '.private')" == true ]] || die 'Use a private template copy.'
pkg=$(git show "${GITHUB_SHA}:app.json" | jq -er .packageId)
[[ "$pkg" == "$(jq -er .packageId app.json)" ]] || die 'Package changed. Start a fresh build.'
dir=keystore
file="$dir/release.p12"
marker="$dir/key-info.json"

mkdir -p "$dir"
if [[ -f "$marker" ]]; then
  [[ -s "$file" && "$(jq -er .package "$marker")" == "$pkg" ]] || die 'Restore the original key and package. Use a new repository for another game.'

  [[ "$(sha256sum "$file" | cut -d' ' -f1)" == "$(jq -er .sha256 "$marker")" ]] || die 'Key backup checksum mismatch.'
else
  [[ ! -e "$file" && -z "$(git log -1 --format=%H -- keystore signing-backup)" ]] || die 'Existing key history. Restore the original backup before building.'
fi
[[ "${SIGNING_PASSWORD:-}" =~ ^[!-~]{20,}$ ]] || die 'Set the SIGNING_PASSWORD Actions secret to 20+ printable ASCII characters without spaces.'
export PASS="$SIGNING_PASSWORD"
key="$RUNNER_TEMP/release.p12"
if [[ ! -f "$marker" ]]; then
  keytool -genkeypair -keystore "$key" -storetype PKCS12 -storepass:env PASS -keypass:env PASS -alias upload -keyalg RSA -keysize 3072 -validity 10000 -dname 'CN=Game Upload'
  cp "$key" "$file"
  jq -n --arg pkg "$pkg" --arg hash "$(sha256sum "$file"|cut -d' ' -f1)" '{package:$pkg,sha256:$hash,alias:"upload",format:"PKCS12"}' > "$marker"
  git add -f -- "$file" "$marker"
  git -c user.name=github-actions[bot] -c user.email=41898282+github-actions[bot]@users.noreply.github.com commit -m 'Persist password-protected upload keystore' -- "$file" "$marker"
  git push origin "HEAD:refs/heads/$GITHUB_REF_NAME"
else
  cp "$file" "$key"
fi
keytool -list -keystore "$key" -storetype PKCS12 -storepass:env PASS -alias upload >/dev/null
