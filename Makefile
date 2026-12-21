SHELL := /bin/bash
.PHONY: pdf check
export SOURCE_DATE_EPOCH := 1797379200
export FORCE_SOURCE_DATE := 1
pdf check:
	@set -eu; out=$$(mktemp -d); trap 'rm -rf "$$out"' EXIT; \
	cp main.tex reader-annotations.tex "$$out"/; \
	(cd "$$out" && latexmk -norc -pdf -interaction=nonstopmode -halt-on-error main.tex); \
	if grep -En 'Warning:|Overfull|Missing character|^!' "$$out/main.log" | head -10 | grep .; then exit 1; fi; \
	if [ "$@" = pdf ]; then cp "$$out/main.pdf" .; \
	else cmp "$$out/main.pdf" main.pdf; fi; \
	sha256sum main.pdf
