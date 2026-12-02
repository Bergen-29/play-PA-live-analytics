# Play PA Live | Tour Scoreboard

I designed a three-phase dice game inspired by Pennsylvania’s touring-show tax credit. My design question was simple. Could I make all six spending tiers reachable, keep Tiers 2 and 3 the most common, and let a player see how much a change in the credit rate matters?

[Play the browser game](https://play-pa-live-tour-scoreboard.emeraldbox13.chatgpt.site)

## One change, 46,656 outcomes

I wanted fewer tours to finish in Tier 1. I changed one face on an equipment die from $400,000 to $1.25 million. The player rolls two six-sided equipment dice three times, which gives 46,656 equally likely face combinations. Counting them shows how one design choice changes the whole distribution.

| Equipment tier | Before | After |
|---|---:|---:|
| 1 | 17.15% | 10.86% |
| 2 | 28.93% | 30.95% |
| 3 | 28.88% | 28.96% |
| 4 | 18.56% | 21.27% |
| 5 | 4.58% | 5.87% |
| 6 | 1.90% | 2.09% |

Tier 1 fell by 6.29 percentage points. Tiers 2 and 3 remained the two most common results. Together they account for 59.91% of games.

## How the analysis works

1. Count each physical die face separately. Repeated dollar amounts occur more often because they appear on more faces.
2. Count rehearsal rolls that meet the 60% Pennsylvania spending threshold. Exactly 96 of 216 pass. Players reroll until they pass, so the final calculation uses only those 96 outcomes, weighted by how often their dollar amounts occur.
3. Combine equipment, accepted rehearsal, and tour spending. Compare the game’s 35% and 45% credits on the same tour, applying its tier cap to both.

Choosing the higher rate increases the credit in 93.03% of games. In the other 6.97%, the lower rate already reaches the cap. These percentages describe outcomes under the game rules. Actual tours, budgets, and awards would require a separate dataset.

## Reproduce the results

Open index.html in a browser to play. To print the probabilities, run the following from this folder with Python 3. No additional packages are required.

```sh
python3 analyze.py
```

The script reads the dice and tier values from index.html. To reproduce the earlier distribution, make a separate copy of the folder, change the $1.25 million face in the first equipment die to $400,000, and rerun the script.

## My role and tools

I set the probability targets, selected the game rules, and refined the dice based on the results. I used ChatGPT to help implement the game and check the calculations. The project uses Python for exact enumeration and HTML, CSS, and JavaScript for the interactive scoreboard.
