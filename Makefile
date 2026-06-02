.PHONY: setup run test lint seed clean

setup:
	python -m pip install -r requirements.txt

run:
	uvicorn app.main:app --reload --port 8001

test:
	python -m pytest -q

lint:
	python -m compileall app tests

seed:
	python scripts/seed.py

clean:
	python -c "import pathlib, shutil; [shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]"
