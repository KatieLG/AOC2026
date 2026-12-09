~ "../helpers/input.ua" ~ ReadSample

Data ← (
  ReadSample "day_08"
)

SplitBy‼ ← ⊜^0⊸≠^1
Last     ← ⊣SplitBy‼□@\s
Parse    ← SplitBy‼Last@\n

Iterate  ← ⍜⟜↘(˜⊂⇌⊸↙+1)        # Single iteration at index
Elements ← ⊃(°□⊢|⋕⊏1|⋕⊣)       # Split parsed input into 3 items
Generate ← ◌⍢(+1⟜Iterate|≥⧻◌)0 # Iterate until desired length

# Part 1
˜↙˜↘ Generate Elements Parse Data
