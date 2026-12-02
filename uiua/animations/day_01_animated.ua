~ "../solutions/day_01.ua" ~ Data Occurences Parse

Colour ← +⊃(
  ×[0 1 0]ⁿ2÷10 # Apply a green scaling hue
| ×[1 1 0]ⁿ4÷7  # And a yellow one with more top heavy scaling
)

# Upscale
U ← ≡▽20▽20

Parse Data
⊂+100⇡900 # include whole of range 100-1000
-1⊕⧻⊸⊛⍆   # group by classification to get counts of occurences

↯30_30      # convert to 30x30 grid
≡⌟≡↧⇡10     # over 10 frames increment intensity
≡U≡≡≡Colour # Colour and upscale

&fwa "animations/gifs/day_01_animated.gif" gif 5
