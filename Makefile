# Checks each manifest against the shape Mayoi's bundled plugins keep.

.PHONY: check install

check:
	@for p in vala swift java lua; do \
		printf '%-8s ' "$$p"; \
		python3 scripts/check.py $$p; \
	done

install:
	@sh ./install.sh
