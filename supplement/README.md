# Dominant versus random Fourier frequencies on Montréal Weather

This pre-submission comparison uses the same MI-SDPA method with two different selections of frequencies. For each history and variable, the random selection used the same number of eligible frequencies as the dominant selection. The parameter scan kept the random frequencies fixed across tested budgets. The outcome is forecast MSE in original units. Larger MSE means that the forecaster made larger errors.

The CSV contains all 18 Weather combinations of three forecasters, two forecast horizons and three seeds. Both evaluations in each pair used the same forecaster checkpoint and test windows. Their MSE values were estimated by interpolation between the adjacent measured budgets enclosing a test-set MAP of 0.05. Four endpoint columns show that bracket for each method. Table 1 of the main study used direct evaluations and has its own results file.

For each row, calculate 100 × (dominant_MSE_original / random_MSE_original − 1). The arithmetic mean of the 18 percentages is **3.544543%**. All 18 differences are positive. The three seeds repeat across forecaster and horizon settings. The count describes paired outcomes and carries no inference of 18 independent datasets or statistical significance. The final percentage uses the random-selection MSE as its denominator in every pair.

Exchange Rate also had 18 attempted pairs. Across those attempts the largest MAP reached by the random-selection MI-SDPA control was **0.024455**. None bracketed 0.05, so there is no Exchange Rate comparison at that budget. No extrapolation was used. This control compares dominant and random support with the same number of frequencies. Gradient-based selection was outside its scope.

The numerical source is the archived aggregate file data/supplement_summary.csv under the two method identifiers MI-SDPA and MI-SDPA-Random. The 18 recalculated effects were independently checked against the archived paired-results ledger. This supplement is optional when reproducing the main paper tables and figures.
