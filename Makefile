install:
	poetry install

run:
	poetry run python app.py

test:
	poetry run pytest -v

clean:
	rm -rf __pycache__
	rm -rf .pytest_cache
