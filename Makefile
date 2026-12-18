.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1650 demo
grafico:
	./bin/ara1650 grafico assets/grafico.svg
serve:
	./bin/ara1650 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1650 grafico .check-grafico.svg
	diff assets/grafico.svg .check-grafico.svg
	rm -f .check-grafico.svg
	./bin/ara1650 demo > /dev/null
	./bin/ara1650 compare exemplo/materiais.json > /dev/null
clean:
	rm -rf target __pycache__ node_modules bin/.ara1650-bin .check-grafico.svg
	find . -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null || true
