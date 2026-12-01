~ "../helpers/input.ua" ~ ReadInput

Data ← (
  ReadInput "day_01"
)

Parse ← ⊜⋕⊸≠@\n
Occurences ← (
  ⍆≡⊂⊸⧆ # pair with occurence number to find most common & sort
  ⍜⇌◴≡⊣ # keep only the last (highest) occurence
)

# Part 1
/×↙¯3 Occurences Parse Data # top 3

# Part 2
/×↙3 Occurences Parse Data # bottom 3
