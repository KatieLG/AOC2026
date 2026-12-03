~ "../helpers/input.ua" ~ ReadInput

Data ← (
  ReadInput "day_03"
)

Parse ← ⊜(=@#)⊸≠@\n # split by newlines and check # equality

New ← (
  ⊃⊢⊣        # take two coords
  ×[1¯1]⇌◡-  # find dx, -dy
  ⊂⊂⊟⊙⊙◌◡∩⌞+ # compute other two coords
)

Squares ← (
  ⊸⧅<2⊚ # Get coordinate tuples
  ≡New  # get new coords for each item
  ◴≡⍆   # keep unique squares
)

NonRotated ← (
  ⊃≡⊢≡⊣ # take the x positions & y positions
  ∩⧻∩◴  # count how many unique ones
  ×∩=₂  # 2 unique for both indicates a non-rotated square
)

Check ← ≡/×≡⌟≡⌟˜∊ # determine if squares are contained in # coord list

# Part 1 (only non-rotated)
/+ Check ▽⊸≡NonRotated Squares Parse Data

# Part 2 (all)
/+ Check Squares Parse Data
