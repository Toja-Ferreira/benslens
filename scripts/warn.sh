#!/usr/bin/env bash
# Keep one GitHub issue with what scripts/watch.py found, assigned to the owner so that GitHub notifies them.
# Usage: scripts/warn.sh NEWS_FILE   (an empty file closes the issue). Run by .github/workflows/pages.yml.
set -euo pipefail
title="Documents to read again"
# Not --author: that goes through GitHub's search, which leaves out issues opened by its own bot.
open=$(gh issue list --state open --limit 200 --json number,title,author -q \
  ".[] | select(.title == \"$title\" and .author.login == \"app/github-actions\") | .number" | head -1)
if [ ! -s "$1" ]; then
  [ -z "$open" ] || gh issue close "$open" --comment "Nothing left to read again."
elif [ -z "$open" ]; then
  gh issue create --title "$title" --body-file "$1" --assignee "$GITHUB_REPOSITORY_OWNER"
elif [ "$(gh issue view "$open" --json body -q .body | tr -d '\r')" != "$(cat "$1")" ]; then
  gh issue edit "$open" --body-file "$1"
  gh issue comment "$open" --body "The list changed." # an edit alone notifies nobody
fi
