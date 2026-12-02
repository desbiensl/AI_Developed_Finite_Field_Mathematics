# SPDX-License-Identifier: MIT
# The committed Markdown is the editable source. The generated TeX is standalone
# alongside the figure. Use "make" with Pandoc and a standard XeLaTeX installation.
PANDOC ?= pandoc
LATEXMK ?= latexmk
NAME := ORDINATE_LAWS

$(NAME).pdf: $(NAME).tex trace_distributions.png
	$(LATEXMK) -xelatex -interaction=nonstopmode -halt-on-error $(NAME).tex

$(NAME).tex: $(NAME).md print-header.tex
	$(PANDOC) --standalone --from=markdown+tex_math_dollars --to=latex \
		--include-in-header=print-header.tex -V papersize=a4 \
		-V geometry:margin=23mm -V fontsize=11pt \
		-V mainfont="Latin Modern Roman" -V mathfont="Latin Modern Math" \
		-o $(NAME).tex $(NAME).md
