# Install and maintain the profile

This directory contains the completed profile source and generated assets. It
does not by itself mean the profile has been published to GitHub.

## Publish the profile README

1. Create or open the public repository **mateocabanal/mateocabanal**. The
   repository name must match the account name for its root README to appear on
   the profile.
2. Add all files from this directory at the repository root, preserving the
   directory structure. Include the generated README.md, assets, data, scripts,
   fonts and license notices, configuration, and the .github/workflows directory.
3. Use **main** as the default branch and commit the files there. The supplied
   workflow deliberately runs and pushes only on main. Review the profile at
   https://github.com/mateocabanal in light and dark appearances and on a phone.

The public README uses native links, picture elements, and expandable details.
Each project card is a separate link to its repository. Light and phone assets
are included alongside the dark desktop versions.

## Keep the activity snapshot current

The supplied GitHub Actions workflow refreshes the public activity snapshot
daily and supports manual dispatch from the repository's Actions tab. Run it
manually after installation for a fresh snapshot.

No personal access token or additional secret is required. The workflow uses
GitHub's automatically supplied GITHUB_TOKEN. Its job needs permission to read
the required public data and write the intended generated updates back to this
repository.

Enable GitHub Actions for the repository. If an account or organization policy
restricts workflow write permission, adjust the permitted repository settings or
use the review process required by that policy. Branch protection or rulesets
can also prevent the workflow from pushing a generated update; they must allow
the chosen update mechanism.

Scheduled workflows run from the default branch. Keep the workflow file there,
and use manual dispatch when checking setup or when a scheduled run has not yet
occurred. A daily schedule is a refresh target, not a guarantee of an exact
execution time.

GitHub can disable scheduled workflows after 60 days without repository activity
in a public repository. Re-enable the workflow from Actions if that happens.

The count includes owned public repositories, including archived ones, while
excluding forks and the profile repository itself. The recent-push list also
omits archived or disabled repositories. A
failed fetch or invalid API response keeps the last valid snapshot rather than
replacing it with false zeroes.

The API timestamps remain in UTC in data/activity.json; the profile displays
dates in Pacific time, using display_timezone from profile.json.

## Edit the profile

- Edit README.template.md for the introduction, navigation, headings, and
  expandable engineering notes. Keep each renderer placeholder exactly once.
- Edit profile.json for project order, titles, descriptions, tags, and links.
  Keep desktop summary lines at 62 characters or fewer, and each mobile summary
  at no more than three lines of 29 characters or fewer.
- Run the supplied generation workflow after editing the template or project
  configuration so the generated README and card assets match the source.
- Review docs/SOURCES.md when changing factual claims. Keep links to the
  projects' actual public source and documentation.

The four header SVGs are locked: preserve the approved JetBrains Mono Nerd Font,
Rosé Pine-inspired palette, smooth M reveal, and absence of a caption beneath the
M. The refresh process must not regenerate or restyle those header files.

The source font and its licenses are included for reproducible card generation.
The SVGs contain glyph outlines, so profile visitors do not need the font
installed.

## Build locally

Use Python 3.12 or newer from the project root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/refresh_activity.py --username mateocabanal --output data/activity.json
.venv/bin/python scripts/render_profile.py
.venv/bin/python scripts/validate_profile.py
```

The fetch command is optional when editing only the design: the checked-in
snapshot can be used offline. The renderer never rewrites the locked headers.

## GitHub references

- [Profile README requirements](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme)
- [Scheduled and manually dispatched workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- [Workflow token and permissions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication)
