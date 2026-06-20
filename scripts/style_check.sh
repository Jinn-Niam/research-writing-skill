#!/usr/bin/env bash
set -euo pipefail

# Usage:
#   bash scripts/style_check.sh <markdown_file>

FILE="${1:-}"
if [[ -z "$FILE" ]]; then
  echo "Usage: bash scripts/style_check.sh <markdown_file>"
  exit 1
fi
if [[ ! -f "$FILE" ]]; then
  echo "File not found: $FILE"
  exit 1
fi

echo "Checking: $FILE"

printf "\n[1] Unnecessary bold markers (** or __):\n"
rg -n '\*\*|__' "$FILE" || echo "OK"

printf "\n[2] List lines (use carefully in manuscript body):\n"
rg -n '^\s*([-*+]\s+|[0-9]+\.\s+)' "$FILE" || echo "OK"

printf "\n[3] Banned transition/emphasis phrases:\n"
rg -ni 'firstly|secondly|lastly|in conclusion|in summary|moreover|furthermore|last but not least|it is worth noting that|it should be emphasized that|importantly|undoubtedly proves' "$FILE" || echo "OK"

printf "\n[4] NIW overclaim phrases requiring manual review:\n"
rg -ni 'guarantees approval|meets all niw requirements|undoubtedly satisfies|proves national interest|will certainly|without question' "$FILE" || echo "OK"

printf "\n[5] Subjective first-person phrases to use carefully in manuscript body:\n"
rg -ni 'in my opinion|i believe|i think|my research proves|i personally' "$FILE" || echo "OK"

printf "\n[6] Consecutive non-empty lines (possible missing paragraph spacing; manual review):\n"
awk '
  {
    if (NR>1) {
      prev=lines[NR-1]
      curr=$0
      if (prev !~ /^\s*$/ && curr !~ /^\s*$/ && prev !~ /^\s*```/ && curr !~ /^\s*```/ && prev !~ /^\s*[#>|-]/ && curr !~ /^\s*[#>|-]/ && prev !~ /^\s*[0-9]+\./ && curr !~ /^\s*[0-9]+\./) {
        print NR-1 ":" prev
        print NR ":" curr
        print "---"
      }
    }
    lines[NR]=$0
  }
' "$FILE" || true

printf "\nDone.\n"
