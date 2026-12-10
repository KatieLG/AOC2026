Expected ← (
  [
    {126865256 22929900}                    # day 1
    {3400 5599}                             # day 2
    {292 1021}                              # day 3
    {8101 1628}                             # day 4
    {14502 41934935}                        # day 5
    {987 "31,53"}                           # day 6
    {"18890,14567" "10034,12343"}           # day 7
    {"gvcnrpvcfwrngvcn" "gnfwrrncvgnfrpvg"} # day 8
    {7947347634 8712366790}                 # day 9
    {31990333440 705196800}                 # day 10
  ]
)
SolutionMap ← map+1⇡⊸⧻Expected
GetSolution ← get⊙SolutionMap

TestDay ← (
  ⟜(&p $"Executing tests for day _" ↙₋₂$"0_")
  GetSolution                                   # get the correct solution
  ⊃(⊙⋅∘°□⊢|⊙∘°□⊣)                               # align actual & expected output
  ˙⍤≍                                           # assert part a is correct
  ˙⍤≍                                           # assert part b is correct
  &p $"Tests passed with runtime: _s\n" ⁅₃¯-now # output runtime
)

NoSolution ← "No Solution"
TooLong    ← "Runtime too long"
Missingb   ← "Missing part b"
SkipDay ← (
  &p $"Skipping tests for day _: _\n" ↙₋₂$"0_" # skip with reason
)

# ---- Tests -----
now
~ "../solutions/day_01.ua"
TestDay 1

now
~ "../solutions/day_02.ua"
TestDay 2

now
~ "../solutions/day_03.ua"
TestDay 3

now
~ "../solutions/day_04.ua"
TestDay 4

now
~ "../solutions/day_05.ua"
TestDay 5

SkipDay 6 Missingb

SkipDay 7 NoSolution

SkipDay 8 Missingb

SkipDay 9 NoSolution

now
~ "../solutions/day_10.ua"
TestDay 10
