# Recipe Knowledge Workspace

This repository is a personal recipe library plus a lightweight knowledge layer for favorites, preferences, and protein tags.

## What Was Executed Today

- Added multiple recipes to `Knowledge/Favorites.md`.
- Captured recipe-specific preferences in `Knowledge/Preferences.md`.
- Created and kept a simplified variant: `Mandarin Pasta Salad - Simplified Fresh.md`.
- Removed a disliked recipe: `Spinach Artichoke Dip.md`.
- Rebuilt `Knowledge/Protein-Tags.md` from the current recipe set plus preference context.
- Created a product draft: `PRD_MiseMate_v0.md`.

## Source-of-Truth Knowledge Files

- Favorites: `Knowledge/Favorites.md`
- Preferences: `Knowledge/Preferences.md`
- Protein tags and preference-informed tags: `Knowledge/Protein-Tags.md`

## Working Rules

- Keep original recipes unchanged when generating variants; save variants as separate files.
- Only delete recipe files when explicitly requested.
- Use linked Markdown entries in knowledge files for recipe references.
- Keep recommendations practical:
  - fridge-photo based: suggest what can be made now vs. what needs a small shopping gap
  - specials-page based: map sale items to matching recipes

## Common Tasks

- Find recipes by ingredient/protein:
  - `rg -ni tofu`
  - `rg -ni "shrimp|chicken|pork|beef"`
- Add a favorite:
  - append a linked recipe entry to `Knowledge/Favorites.md`
- Add a preference:
  - append a recipe-linked note to `Knowledge/Preferences.md`
- Refresh protein tags:
  - update `Knowledge/Protein-Tags.md` from current `.md` recipes and preference notes
