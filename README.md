# BQP

Pelican builds the Markdown in `blog-source/content/` using the Taylor theme.
The server serves the committed `www/` directory. It needs no Python packages.

## Local setup

From the repository root, using Python 3.14 and Bash, run

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

In a new shell, repeat only the activation step. To update dependencies,
install Pelican with its Markdown extra in a fresh environment, run
`python -m pip check` and regenerate `requirements.txt` with `python -m pip freeze`.
Review the resulting HTML changes before committing the update.

## Preview

From the repository root, run

```bash
./blog-source/render-test.sh
python -m http.server --bind 127.0.0.1 --directory preview 8000
```

Open <http://127.0.0.1:8000/>. Rebuild after editing, then refresh the page.
The preview uses relative links and omits Disqus. Stop the server with Ctrl+C.
Run `python -m unittest discover -s tests` to check both builds in a temporary
directory without changing the site.

## Publish

Run `./blog-source/render-publish.sh` from the repository root. It rebuilds **all of `www/`**.
Save any local edits there first. Drafts are public under `/drafts/` even
though the article index omits them. Keep private notes outside `content/`.

Review `git status` and `git diff`. Stage the source and corresponding generated
files by name, including any new images or removed pages. Commit and push to
`master`, then use the existing server deployment script to pull the changes.
