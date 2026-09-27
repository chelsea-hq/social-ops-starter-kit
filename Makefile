PYTHON ?= python3
PACKAGE ?= /tmp/marketing-hub-kit.zip
BRAND_NAME ?= Acme Studio
BRAND_SLUG ?= acme-studio
BRAND_OFFER ?= We help expert teams turn source material into approved weekly content.
BRAND_AUDIENCE ?= founder-led service teams
REVIEW_OWNER ?= Brand Owner
SOURCE_TITLE ?= Founder Interview
SOURCE_URL ?= https://www.youtube.com/watch?v=example
SOURCE_SLUG ?= founder-interview
SHORTFORM_PLATFORMS ?= TikTok, Instagram Reels, YouTube Shorts

.PHONY: doctor demo review audit scan pycheck test check smoke package clean-demo create-brand onboard export-marketing-context shortform-package brand-graphics

brand-graphics:
	$(PYTHON) scripts/render_brand_graphics.py --open

doctor:
	$(PYTHON) scripts/doctor.py

demo:
	$(PYTHON) scripts/run_demo.py --open

review:
	$(PYTHON) scripts/build_approval_gallery.py --brand "$(BRAND_NAME)" --open

audit:
	$(PYTHON) scripts/release_audit.py

scan:
	$(PYTHON) scripts/scan_sensitive.py .

pycheck:
	$(PYTHON) -m py_compile scripts/*.py

test:
	$(PYTHON) -m unittest discover -s tests -v
	node --test tests/review.test.cjs

check: pycheck test doctor audit scan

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

onboard:
	$(PYTHON) scripts/onboard.py \
		--name "$(BRAND_NAME)" \
		--slug "$(BRAND_SLUG)" \
		--offer "$(BRAND_OFFER)" \
		--audience "$(BRAND_AUDIENCE)" \
		--review-owner "$(REVIEW_OWNER)" \
		--no-input \
		--force

export-marketing-context:
	$(PYTHON) scripts/export_marketing_context.py --brand "$(BRAND_SLUG)"

shortform-package:
	$(PYTHON) scripts/create_shortform_package.py \
		--brand "$(BRAND_SLUG)" \
		--title "$(SOURCE_TITLE)" \
		--source-url "$(SOURCE_URL)" \
		--source-slug "$(SOURCE_SLUG)" \
		--platforms "$(SHORTFORM_PLATFORMS)"
