PYTHON ?= python

run:
	$(PYTHON) -m uvicorn app.main:app --reload

install:
	$(PYTHON) -m pip install -r requirements.txt

freeze:
	$(PYTHON) -m pip freeze > requirements.txt

delete:
	rm -rf .venv __pycache__