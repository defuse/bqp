# Working on BQP

## Project decisions

- Keep this a small Pelican blog. Preserve the existing design, article text,
  permalinks and Disqus identifiers. Ask before changing public URLs or behavior.
- Commit the generated production site in `www/`. The server checks out
  `master` and pulls with `--ff-only`. Keep the server script unchanged.
- Check both `origin/master` and `github/master` before updating the site.
  Use the GitHub history through `4bf6797` as the base for the maintenance
  work. It includes Seven, its illustrations and article heading anchors.
- Keep the music production draft in `blog-source/` alongside the other
  unpublished drafts. Files there stay out of both builds.
- Keep both existing draft URLs published for now. The drafts directory
  is public. Remove the six duplicate numbered index and author pages
  (numbers 2 through 4). Keep the unnumbered pages.
- Use a Python virtual environment, pinned requirements and the two render
  scripts in `blog-source/`. Keep previews separate from production and
  disable analytics and comments in previews.
- Remove the retired Piwik integration, including its fallback image.
  Keep Disqus on published articles.
- Keep build instructions in `README.md`. Avoid extra infrastructure for this blog.

## Design review

- Start on `design/responsive-index` with the responsive layout and homepage.
  Keep the graph paper, white page, existing typefaces and single article
  list. Use a BQP masthead, the author's name, year headings and short dates.
- The first pass was approved. Integrate the footer into the page, keeping
  all category and external destinations. Make article navigation and
  publication details easy to find. Follow the system light or dark theme
  in CSS. Keep the local server available for review.

## Working agreements

- Flag problems directly. Stop and ask about damaged prompts, conflicting
  instructions or ambiguous design choices. Record new decisions here or in
  the relevant spec and commit them before implementation.
- Read each affected site before editing. Search by pattern but edit
  deliberately. Reuse existing code and remove replacements in the same
  change. Avoid speculative abstractions and unrelated cleanup.
- Fail loudly. Use `set -euo pipefail` in Bash. Validate input at boundaries,
  preserve invariants, and report specific errors. Keep data separate from
  executable code. Use established dependencies and ask before adding
  unfamiliar ones.
- Ship tests with behavior changes. Exercise real success and failure cases,
  compare exact results and check that tests detect regressions. Run bounded
  checks before committing. Investigate failures with the user before
  changing expectations. Inspect rendered output for visual changes.
- Check Git status and stage explicit paths only. Protect existing local
  edits, including generated files. Make one imperative commit per logical
  change. Review the committed diff for security issues and report findings.
- Report what was verified and leave final acceptance to the user. Do not
  push or deploy without approval.
