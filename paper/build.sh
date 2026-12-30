#!/bin/sh
set -eu
cd "$(dirname "$0")"
export SOURCE_DATE_EPOCH=1798585963 FORCE_SOURCE_DATE=1
mkdir -p build
for pass in 1 2 3 4; do
    pdflatex -file-line-error -interaction=nonstopmode -halt-on-error \
        -output-directory=build main.tex >"build/pass-$pass.txt" || {
        tail -40 "build/pass-$pass.txt"
        exit 1
    }
done
if grep -E 'undefined references|undefined citations|Rerun to get|Overfull|Missing character' build/main.log; then
    exit 1
fi
printf '%s\n' "Built paper/build/main.pdf"
