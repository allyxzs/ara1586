.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1586 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1586 demo
grafico:
	./bin/ara1586 grafico assets/grafico.svg
serve:
	./bin/ara1586 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1586 grafico /tmp/ara1586-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1586-grafico-check.svg
	./bin/ara1586 demo > /dev/null
	./bin/ara1586 check exemplo/contracts.json > /dev/null
clean:
	rm -rf target __pycache__ node_modules dist bin/.ara1586-bin
	find . -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null || true
