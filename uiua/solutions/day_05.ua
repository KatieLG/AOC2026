~ "../helpers/input.ua" ~ ReadSample

Data ← (
  ReadSample "day_05"
)

Parse ← ⊜(□↘1↘¯1)⊸≠@\s # extract each button text
Transform ← (
  ⊃⊣⊢⊙°⋕  # take find replace & number as strings
  ⊙⊸(↧1⦷) # mask occurences of first number
  ⍜⊙▽˜⋅∘  # under selection replace with second
  ⋕       # convert back to number
)
Button ← (
  {"bksp" "oct" "->" "/" "*"} # possible matches
  ⍣⊢5⊚⊸≡⌟(/↥⌕°□)              # find index of hit (else 5)
  ⨬(⋅⍜°⋕(⊂@0↘¯1)              # bksp - remove last digit
  | ⋕/◇⊂°⋕ ⊂0 ⇌⊥⋅8            # oct - get base 8 digits
  | Transform                 # find & replace
  | ⌊÷⋕↘1                     # division
  | ×⋕↘1                      # mult
  | ⋕˜⊂⊙°⋕                    # addition (as strings)
  )
)
ApplySeq ← (
  ⊙0                       # start with 0
  ◌⍢(⊙Button⊃(↘₁|°□⊢)|>0⧻) # apply buttons until done
)
ApplyAcross ← (
  ˜⊞(Button°□) # Apply all buttons to all numbers
  ◴♭           # flatten and deduplicate results
  ▽⊸≤₉₉₉₉      # remove any results >9999
)
Unseen ← (
  /+◡≡⌟⌕  # find indexes already in reachable
  ⊙▽⤙⤚⋅◌¬ # keep the ones not already seen
)
Iterate ← (
  ⊸⊙ApplyAcross # apply buttons across array
  ⊸⊂Unseen      # find the unseen elements and append to reachable
)

# Part 1
/+◴ ≡ApplySeq ⧅⋅⋅1 3 Parse Data # sum possible numbers from all combos of 3

# Part 2
/+ ⊙⋅◌ ⍢(Iterate|>0⋅⧻) [0] [0] Parse Data # iterate until no new findings and sum result
