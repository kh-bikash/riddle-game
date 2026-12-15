
# Mystic Riddle Quest

A small Flask riddle game with ten built-in questions. It runs without an API account or secret and is ready for Vercel's Flask deployment.

## Run locally

```bash
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. To deploy, import this repository in Vercel; `app.py` is the Flask entrypoint and there is no build command or environment variable to configure.

![Riddle Game screenshot](1111.png)
