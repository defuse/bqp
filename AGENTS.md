# Working on BQP

- Keep this a small Pelican blog. See `README.md` for setup and rendering.
- Check both Git remotes before starting work. They can have different histories.
- Keep unpublished drafts outside `blog-source/content/`. Drafts inside it
  are public under `/drafts/`.
- Preserve article URLs and Disqus identifiers. Ask before changing public URLs.
- Keep previews separate from `www/`. Review and commit generated production
  files with their sources. The server pulls `master` with `--ff-only`.
- Protect local edits. Stage explicit paths, run bounded tests, and inspect
  visual changes in the browser. Do not push or deploy without approval.
