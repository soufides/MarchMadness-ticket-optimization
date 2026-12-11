# March Madness Tournament Ticket Optimization

A three-person Operations Research I group project on ticket planning for the NCAA tournament, beginning with the Sweet Sixteen. The project formulates a mixed-integer optimization model and studies baseline ticket sales, sensitivity, ticket pricing, expert predictions, and a known-champion scenario.

## Problem definition

At the start of the Sweet Sixteen, 16 teams remain and 15 games are scheduled. The organizer decides how many multi-game Team Passes to sell for each team. A pass is valid for each game that its team reaches. The organizer can also sell single-game tickets for seats left after accounting for Team Pass holders. Each game has a capacity of 10,000 seats.

The number of Team Pass holders expected at later games depends on the tournament bracket. For a game selected for an expert prediction, the predicted winner advances with its Team Pass holders and the losing team is eliminated. If a game is not selected for prediction, the model assumes an equal 50–50 chance for either team to advance. When Team Pass holders exceed a game's capacity, excess holders are displaced and compensated at twice the single-game ticket price. The objective is to maximize ticket revenue minus compensation. In the baseline case, exactly three games are selected for perfectly accurate expert predictions.

## Tournament bracket

The figure shows the 16-team bracket, game numbers, and single-game ticket prices used in the project.

<img src="baseline-model/assets/march-madness-bracket.png" alt="March Madness tournament bracket" width="520" height="595">

*Figure 1. Tournament bracket and game ticket prices from the project assignment.*

## Project parts

| Part | Folder | Description |
| --- | --- | --- |
| A–B | [baseline-model/](baseline-model/README.md) | Mathematical formulation and baseline optimization model |
| C–D | [sensitivity-analysis/](sensitivity-analysis/README.md) | Sensitivity analysis of model parameters and solution structure |
| E | [ticket-pricing/](ticket-pricing/README.md) | Individual-ticket price scenarios and selection of games for price changes |
| F | [expert-predictions/](expert-predictions/README.md) | Comparison of three and four expert predictions |
| G | [known-champion/](known-champion/README.md) | Optimization when Michigan is assumed to win the tournament |

## Team and contributions

This project was completed collaboratively by Rojin Soufiabadi, Mahsa Sarsangi, and Neda Abedini. Rojin's main contributions focused on the mathematical formulation and the final two analyses, Parts F and G. All project sections were developed jointly.

## Software

The optimization models use Python and PuLP. The Part C analysis also uses Matplotlib.
