# CS105 Week 9 — Miraliev Azam

A four-page personal website built with Flask, Jinja, HTML, CSS, and JavaScript.

## Run locally

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m flask --app app run --debug
```

Open <http://127.0.0.1:5000/>. The site has separate Home, About, Projects, and Contact routes. Projects are rendered from the `PROJECTS` list in `app.py`.

## PythonAnywhere

Clone this repository into `~/cs105-week-9`, install the requirements in a PythonAnywhere virtual environment, then use this in the new web app's WSGI configuration (replace the username):

```python
import sys

path = "/home/YOUR_USERNAME/cs105-week-9"
if path not in sys.path:
    sys.path.insert(0, path)

from app import app as application
```

Set the web app's virtualenv to `/home/YOUR_USERNAME/.virtualenvs/cs105` and reload the app.
