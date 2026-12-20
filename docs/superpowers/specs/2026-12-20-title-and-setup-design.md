# Title screen and character setup (2026-12-20)

## Why
Samuel wants a fancy title screen and a setup step where the build of the
character is the difficulty choice, with a hardcore mode for the brave.

## What (agreed in the thread)
- Title: game logo + New game / Load game / Settings, animated (glass dome, mist, leaves). Single file, no assets.
- New game -> **Setup** screen first: Species (the 6 current ones, unchanged), Size (Large/Medium/Small), Conviction (Optimistic/Steady/Unyielding).
  Size and Conviction go from easy to hard, each with a funny blurb, no numbers.
- Picking the hardest Size AND Conviction = **HARDCORE**: no saves, no start-of-day autosave, digestion = game over, back to title.
- Character info panel in words: Health, Stamina, Strength, Resistance, Capacity, Modifiers.
  - Health: size + conviction. Stamina: conviction. Strength: species. Resistance: size (damage and acid taken).
    Capacity: species hold + hold perk. Modifiers: the hidden perks from PR 7 (escape/hold/tough).
- Then the HR letter, then the employee form (name only). Aptitude is removed (no scene uses it).
- Numbers stay hidden in play.

## Approaches
1. Sizes/convictions as new lists in the script JSON (editable like species) - **picked**: Samuel edits data, not code.
2. Hard-coded in JS - rejected, Samuel can't tune it.

## Builder calls
- Base strength/agility 5 -> 6 to make up for the lost aptitude bonus.
- Size shifts height (+8 / 0 / -8 cm), so "taller_than" checks follow.
- New `if` keys `size`, `conviction`, `hardcore`; text `{conviction}`.
- Old saves load as Medium + Steady, not hardcore.
