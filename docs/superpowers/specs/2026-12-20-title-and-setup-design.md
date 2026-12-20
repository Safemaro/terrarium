# Title screen and character setup (2026-12-20)

## Why
Samuel wants a fancy title screen and a setup step where the difficulty is part of building the character, with a hardcore mode for the brave.

## What (agreed in the thread)
- Title: logo + New game / Load game / Settings, animated (glass dome, mist, leaves, rain). Single file, no assets.
- New game -> setup screen: 3 difficulty bars with 4 levels each, fancy names, never "easy/hard":
  Size (Large, Medium, Small, Pocket-sized), Conviction (Optimistic, Steady, Unyielding, Spite-powered),
  The city's appetite (Picky eaters, Peckish, Ravenous, Apex buffet). Species stays: the 6 current ones, not a bar.
- All 3 bars on the last level -> a decorated confirmation (liability waiver). Signing = HARDCORE: no saves, no start-of-day autosave, digestion = game over.
- Character info panel in words and bars: Health, Stamina, Strength, Resistance, Capacity, Modifiers.
- Then the HR letter, then the form (name only). Aptitude removed (no scene used it).

## Approaches
1. Bars as data in the script JSON (`difficulty`) - picked: Samuel can rename and retune without code.
2. Hard-coded in JS - rejected.

## Builder calls
- Base strength/agility 5 -> 6 to make up for the lost aptitude bonus.
- Size shifts height (+8 / 0 / -8 / -15 cm). Appetite scales enemy damage and grip.
- New `if` keys `size`, `conviction`, `appetite`, `hardcore`; text `{conviction}`.
- Old saves load as the second level of each bar, not hardcore.
