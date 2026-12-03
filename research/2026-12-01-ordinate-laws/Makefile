# SPDX-License-Identifier: MIT
PYTHON ?= python3
NAME := ORDINATE_LAWS
BUILDER := ../build_supplement.py
SOURCES := $(NAME).md $(BUILDER) ../supplement-style.tex ../supplement-layout.lua print-header.tex

.PHONY: all
all:
	$(PYTHON) $(BUILDER) $(NAME).md

$(NAME).pdf: $(SOURCES) trace_distributions.png
	$(PYTHON) $(BUILDER) --pdf-only $(NAME).md

$(NAME).tex: $(SOURCES)
	$(PYTHON) $(BUILDER) --tex-only $(NAME).md

$(NAME).docx: $(SOURCES) trace_distributions.png
	$(PYTHON) $(BUILDER) --docx-only $(NAME).md
