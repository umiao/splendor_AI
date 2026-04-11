CLAUDE.md — PRD 01: Game logic, media assets, and playable web prototype
Status: Draft
Owner: Research/ML + Frontend
Milestone: M1 (Weeks 1–2)
Problem / Opportunity
We need a rules-accurate Splendor engine and a small web app to validate gameplay, assets, and UX while unblocking RL work. Media assets in media_asset/ must be standardized.
Requirements
Rules-complete engine with legal move generation, scoring, nobles, token caps, reservation, deck refill, and endgame (≥15 VP then finish round).Determinism & seeding for reproducible replays; state hashing for transposition tables.Media asset pipeline: split incoming card/noble sprites in media_asset/, generate individual PNGs, index numerically, and export JSON mapping.Web prototype: 2-player local play + vs baseline bot; tabletop layout; displays card & noble images via index mapping.Test suite: 30+ edge cases + fuzz tests.User stories
As a developer, I can run npm run dev and play a 2-player Splendor game in the browser.As a researcher, I can call env.step() and get the same result with the same seed.As a designer, I can update assets in media_asset/ and regenerate an index without code changes.Technical plan.
Also we can set a AI based (keep it managed and organized) to pick a random legal move.
1) Engine (Python 3.11)
Entities: GameState, PlayerState, Card, Noble, Bank, Decks.API (Gym-like): reset(seed), step(action), legal_actions(), observe(player_id, canonical=True).Deterministic PRNG stream for draws.State hash for caching.2) Action space v1
Flat discrete space (≈50 actions): take-3, take-2-same, reserve (table/deck), buy (table/hand). Token return handled by a deterministic policy (least-useful-drop) to keep space small.3) Media asset pipeline
Source: media_asset/cards.png (or folder of sheets), media_asset/nobles.png.
Script: scripts/slice_assets.py will slice into public/assets/cards/card_{tier}_{idx}.png and public/assets/nobles/noble_{idx}.png.Index: assets_index.json with a stable mapping from card_id to image path and properties.Versioning: bump assets_index.version when regenerated.4) Web prototype (TypeScript + React + Vite)
Light, responsive board layout; Seat order 2 players; interactive token picking, reserve, buy.Baseline bot (GreedyVP) as opponent; debug panel to show legal actions and state.Deliverables
env/ engine package with tests.scripts/slice_assets.py and generated public/assets/**.web/ prototype with minimal UI & bot.CI: unit tests + lint + typecheck.Acceptance criteria
Playable end-to-end 2-player game in browser.All tests pass locally and in CI; 100k random games with zero assertion failures.Risks & mitigations
Asset irregularities → make slicer parametric (grid size, offsets); manual override config supported.Action-space mismatch with RL → document action IDs and freeze for v1.