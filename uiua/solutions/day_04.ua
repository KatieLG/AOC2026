~ "../helpers/input.ua" ~ ReadInput

Data ← (
  ReadInput "day_04"
)

Split ← ⊜□⊸≠@\n # split by newlines
Join  ← ▽⊸≠@\n  # remove newlines
Chunk ← ⬚@?⧈⌞∘  # split into chunks of given size with wildcard filler
Check ← (
  ≡(⧻◴▽⊸≠@?)⍉ # find unique non-wild card elements in each column
  ≍¤1◴↥1      # check if they're all the same (or none)
)
Shortest ← (
  +1⇡⊸⧻           # Between 1 & length of barcode
  ≡⌟(Check Chunk) # check whether the subset is valid
  +1/↧⊚           # shortest is 1 more than the lowest non-zero index
)

# Part 1
/◇+ ⍚Shortest Split Data # Sum up the shortest valid sequences

# Part 2
⊙◌⍢(+1|¬Check Chunk)1 Join Data # Keep incrementing chunk size until valid
