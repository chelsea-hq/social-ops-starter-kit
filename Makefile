PYTHON ?= python3
PACKAGE ?= /tmp/social-ops-starter-kit.zip
BRAND_NAME ?= Acme Studio
BRAND_SLUG ?= acme-studio
BRAND_OFFER ?= We help expert teams turn source material into approved weekly content.
BRAND_AUDIENCE ?= founder-led service teams
REVIEW_OWNER ?= Brand Owner

.PHONY: doctor demo audit scan pycheck check smoke package clean-demo create-brand

doctor:
	$(PYTHON) scripts/doctor.py

demo:
	$(PYTHON) scripts/run_demo.py
	@echo "Open content/review/index.html in a browser to review the demo."

audit:
	$(PYTHON) scripts/release_audit.py

scan:
	$(PYTHON) scripts/scan_sensitive.py .

pycheck:
	$(PYTHON) -m py_compile scripts/*.py

check: pycheck doctor audit scan

smoke:
	$(PYTHON) scripts/smoke_test.py

package:
	bash scripts/package_starter_kit.sh "$(PACKAGE)"

clean-demo:
	rm -f content/review/index.html content/review/assets.json
	rm -f content/review/assets/demo-content-flow.svg
	rm -f content/review/assets/demo-drive-handoff.svg
	rm -f content/review/assets/demo-reel-cover.svg

create-brand:
	$(PYTHON) scripts/create_brand.py "$(BRAND_NAME)" \
		--slug "$(BRAND_SLUG)" \
		--offer "$(BRAND_OFFER)" \
		--audience "$(BRAND_AUDIENCE)" \
		--review-owner "$(REVIEW_OWNER)" \
		--write-env
