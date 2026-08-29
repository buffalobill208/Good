# PRD: MiseMate v0

## Product Name
`MiseMate`

## Tagline
AI-assisted personal sous chef that remembers your taste, pantry, and routine.

## 1. Product Overview
MiseMate is a mobile-first app that organizes personal recipes, remembers evolving preferences, and helps decide what to cook based on fridge contents and local market specials.

## 2. Problem Statement
Home cooks keep recipes in scattered files, repeatedly re-decide favorites/variations, and lose time figuring out what to cook with available ingredients or weekly sale items.

## 3. Goals
- Centralize and index personal recipe files.
- Maintain favorites as a living list.
- Persist recipe-specific preferences and substitutions.
- Recommend meals from fridge photos and store specials.
- Draft simplified recipe variants with fewer ingredients and smaller portions.

## 4. Non-Goals (v0)
- Grocery delivery checkout and payments.
- Medical nutrition planning.
- Social/community recipe sharing.

## 5. Target User
- A home cook with a personal recipe collection (Markdown/PDF/URL), strong preferences, and interest in practical weekly planning.

## 6. Core User Jobs
- Add/remove favorites.
- Save recipe-specific preferences.
- Query recipes by ingredient/protein.
- Ask what can be cooked from current fridge inventory.
- Match weekly specials to recipes.
- Generate simplified “fresh version” variants.
- Remove disliked recipes from the active collection.

## 7. MVP Feature Scope
- Recipe import: Markdown first; PDF and URL import in v1.
- Structured indexing: proteins, ingredients, prep style, source.
- Favorites management.
- Preference memory per recipe.
- Variant drafting with save-as-new-recipe behavior.
- Fridge image ingredient detection + recipe matching.
- Sales URL ingestion + recipe ranking.

## 8. Functional Requirements
- `FR-1`: Import recipe files from local storage.
- `FR-2`: Extract structured recipe metadata (ingredients, proteins, tags).
- `FR-3`: Mark/unmark favorites.
- `FR-4`: Create and persist recipe-level preference notes.
- `FR-5`: Generate and save simplified recipe variants.
- `FR-6`: Remove recipe from active library on explicit user request.
- `FR-7`: Support ingredient/protein queries (e.g., tofu, shrimp, chicken).
- `FR-8`: Parse specials-page URL and rank matching recipes.
- `FR-9`: Analyze fridge image and output:
  - “Can make now”
  - “Can make with small shopping gap”
- `FR-10`: Keep knowledge artifacts (favorites, tags, preferences) synchronized.

## 9. Non-Functional Requirements
- Mobile-first UX (iOS-first architecture, Android-ready).
- Offline read access for recipes and preferences.
- Sync updates under 5 seconds for text edits.
- Explainable recommendations with short rationale.
- Private-by-default user data with encryption at rest and in transit.

## 10. Data Model (Core Entities)
- `Recipe`: title, source, ingredients, steps, tags, status.
- `Favorite`: recipe_id, rank, created_at.
- `Preference`: recipe_id, note_type, note_text, priority.
- `IngredientTag`: normalized term, linked recipe_ids.
- `FridgeSnapshot`: image, detected_items, confidence, captured_at.
- `SaleItem`: source, item_name, price, valid_from, valid_to.
- `Recommendation`: recipe_id, reason_codes, missing_items, confidence.

## 11. AI Product Rules
- Preserve original recipe; save edits as variant drafts.
- Never delete/overwrite recipe content without explicit user request.
- Clearly separate confirmed vs inferred ingredient matches.
- Learn from accept/reject interactions to tune suggestions.

## 12. Primary Screens
- Home: “What should I make this week?”
- Library: searchable recipe list with filters.
- Recipe Detail: favorite toggle, preferences, variants.
- Fridge Match: image capture/upload + match results.
- Market Match: specials URL + ranked recipe suggestions.
- Knowledge: favorites, protein tags, preference log.

## 13. Success Metrics (First 60 Days)
- 70% weekly active users run at least one recommendation workflow.
- 50% of users save at least 3 preferences.
- 40% of accepted recommendations come from fridge/sale matching.
- <10% manual corrections for protein/ingredient tagging.

## 14. Delivery Phases
1. v0: recipe import/index + favorites + preferences.
2. v1: variant drafting + ingredient/protein query + recommendation rationale.
3. v1.1: fridge vision + specials URL matching.

---

## V1 Backlog

## Priority Legend
- `P0`: Required for v1 launch
- `P1`: High-value for v1, can slip if needed
- `P2`: Nice-to-have, post-v1 if needed

## Epic A: Recipe Library and Knowledge Core
- `P0` Story A1: As a user, I can import Markdown recipes from local storage.
  - Acceptance criteria:
  - Recipe appears in library within 3 seconds after import.
  - Title, ingredients, and steps are parsed and stored.
- `P0` Story A2: As a user, I can mark/unmark favorites from list and detail views.
  - Acceptance criteria:
  - Favorite state syncs to knowledge store immediately.
  - Favorites view updates without app restart.
- `P0` Story A3: As a user, I can save recipe-specific preference notes.
  - Acceptance criteria:
  - Note is visible on recipe detail and in knowledge view.
  - Notes persist across app relaunch.
- `P1` Story A4: As a user, I can remove a recipe from active library.
  - Acceptance criteria:
  - Recipe disappears from library and recommendations.
  - Action logged in audit trail.

## Epic B: Query, Tagging, and Recommendation
- `P0` Story B1: As a user, I can ask “what recipes use X ingredient/protein?”
  - Acceptance criteria:
  - Query returns matching recipes ranked by direct ingredient match.
  - Response includes concise rationale.
- `P0` Story B2: As a user, I can run “what should I cook this week?” with ranked outputs.
  - Acceptance criteria:
  - Output includes 3 recommendations with why each was chosen.
  - Includes missing-item list per recipe.
- `P1` Story B3: As a user, my stored preferences affect ranking and recipe guidance.
  - Acceptance criteria:
  - Recommendations incorporate substitutions/dislikes.
  - Explanation references relevant preference notes.

## Epic C: Recipe Variant Drafting
- `P0` Story C1: As a user, I can generate a simplified recipe variant (fewer ingredients, smaller portions).
  - Acceptance criteria:
  - Variant is saved as a separate recipe record.
  - Original recipe remains unchanged.
- `P1` Story C2: As a user, I can accept/edit/reject generated variant drafts.
  - Acceptance criteria:
  - User edits persist and become the new active variant version.
  - Rejected drafts are archived, not deleted.

## Epic D: Fridge and Market Matching
- `P1` Story D1: As a user, I can upload/take a fridge photo and get likely ingredient detection.
  - Acceptance criteria:
  - Output includes detected items with confidence scores.
  - Recommendations split into “can make now” and “small gap”.
- `P1` Story D2: As a user, I can provide a store specials URL and receive recipe matches.
  - Acceptance criteria:
  - Parsed specials include item name and valid date range when available.
  - Recommended recipes reference matching sale items.
- `P2` Story D3: As a user, I can combine fridge + specials in one weekly plan.
  - Acceptance criteria:
  - Plan returns top 3 recipes plus consolidated shopping list.

## Epic E: Reliability, Privacy, and Observability
- `P0` Story E1: As a user, my recipe and preference data is private by default.
  - Acceptance criteria:
  - Data encrypted at rest and in transit.
  - No external sharing without explicit user opt-in.
- `P0` Story E2: As a team, we can trace recommendation decisions for debugging.
  - Acceptance criteria:
  - Logs include inputs, ranked outputs, and reason codes.
  - Personally identifying fields redacted in telemetry.
- `P1` Story E3: As a user, I can use core library features offline.
  - Acceptance criteria:
  - Offline access to recipes, favorites, and preferences works.
  - Sync resolves conflicts deterministically once online.

## V1 Exit Criteria
- All `P0` stories complete and accepted.
- At least 80% of `P1` stories complete.
- Recommendation quality reaches:
  - 70%+ user “useful” rating in internal dogfood testing.
  - 90%+ successful parse rate for Markdown recipes.
