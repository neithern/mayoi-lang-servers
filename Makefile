# Checks each manifest against the shape Mayoi's bundled plugins keep.

PLUGINS := vala swift java lua

.PHONY: check install

check:
	@for p in $(PLUGINS); do \
		printf '%-8s ' "$$p"; \
		python3 scripts/check.py $$p; \
	done
	@printf '%-8s ' "root"; \
	python3 scripts/check.py . $(PLUGINS)

install:
	@sh ./install.sh
