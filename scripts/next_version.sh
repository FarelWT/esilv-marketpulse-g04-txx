#!/usr/bin/env bash
set -euo pipefail

last_tag() {
  local tags tag
  local version='^v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$'
  tags=$(git tag --merged HEAD --sort=-version:refname) || return
  while IFS= read -r tag; do
    if [[ "$tag" =~ $version ]]; then
      echo "$tag"
      return
    fi
  done <<< "$tags"
}

commits_since() {
  local range=HEAD
  if [[ -n "$1" ]]; then
    range="$1..HEAD"
  fi
  git log "$range" --format='%s%n%b'
}

bump_type() {
  local log
  log=$(cat)
  if grep -qE '^[a-z]+(\(.+\))?!:|^BREAKING CHANGE:' <<< "$log"; then
    echo major
  elif grep -qE '^feat(\(.+\))?:' <<< "$log"; then
    echo minor
  elif grep -qE '^fix(\(.+\))?:' <<< "$log"; then
    echo patch
  else
    echo none
  fi
}

next_version() {
  local major minor patch
  IFS=. read -r major minor patch <<< "${1#v}"
  case "$2" in
    major) echo "v$((major + 1)).0.0" ;;
    minor) echo "v$major.$((minor + 1)).0" ;;
    patch) echo "v$major.$minor.$((patch + 1))" ;;
  esac
}

main() {
  local last type next
  last=$(last_tag)
  type=$(commits_since "$last" | bump_type)
  last=${last:-v0.0.0}
  if [[ "$type" == none ]]; then
    echo "Pas de nouvelle version depuis $last."
    return 0
  fi

  next=$(next_version "$last" "$type")
  echo "Version actuelle : $last. Prochaine version : $next ($type)."
  if [[ -n "${GITHUB_OUTPUT:-}" ]]; then
    printf 'next=%s\n' "$next" >> "$GITHUB_OUTPUT"
  fi
}

if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  main "$@"
fi
