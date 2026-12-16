---
id: PE2
num: 2
title: Exam 2 practice questions
pdf: assignments/exam2-practice.pdf
solutions: assignments/exam2-practice-solutions.pdf
lectures: L12, L13, L14, L15, L16, L17, L18, L19, L20, L21, L22, L23
data:
topics: true/false, multiple regression coefficients, overall F test vs t tests, RSS and added predictors, VIF, adjusted R², interactions, calibration, partial autocorrelation, correlated errors, generalized least squares, leverage, collinearity, log-log model, nested models, holding predictors constant, outliers, coding categories, logistic regression interpretation, indicator variables, reading lm and glm output
summary: Worked answer key for the Exam 2 practice questions, checked against the instructor's official solutions (linked below). The official key only marks the right choice for Sections 1 and 2, so the reasoning and the traps there are added. Try each question on paper first, then check here.
---

=== big picture ===

## What this practice set covers

| Topic | Questions | Notes |
|---|---|---|
| Outliers, leverage, log–log model | 11, 13, FR 2 | [L12](#L12) |
| Multiple regression, F tests, adjusted $R^2$ | 1, 2, 3, 5, 15, FR 1 | [L13](#L13), [L14](#L14), [L15](#L15) |
| Collinearity and VIF | 4, 12 | [L16](#L16) |
| Categorical predictors and interactions | 6, 14, FR 3, FR 5 | [L17](#L17), [L18](#L18) |
| Logistic regression | 7, FR 4 | [L19](#L19), [L20](#L20) |
| Time series, correlated errors, GLS | 8, 9, 10 | [L21](#L21), [L22](#L22), [L23](#L23) |

:::tip Two slips in the official PDFs
- **FR 4 output:** the `experience` row doesn't add up. $-0.08/0.028 = -2.86$, but the table prints $z = -2.424$. The printed p-value (0.015) matches $-2.424$, so the standard error is probably the typo. No answer on this page depends on it.
- **FR 5(b) key:** the two equations end in "$-\,0.32 \cdot$ age." They should be "$+\,0.32 \cdot$ age," because the `Age` estimate is $+0.32$. The age terms cancel, so the answer (5.4) is still right.
:::

=== problems ===

## Section 1 · True or false

### box: 1 · Same coefficients as simple regression?
question: In $\hat y = \hat\beta_0 + \hat\beta_1 x_1 + \hat\beta_2 x_2$, each estimated coefficient has the same value as in a simple regression using only that predictor. The advantage of multiple regression is more straightforward predictions.
explain:
- **FALSE.** The coefficients generally **change** when another predictor joins the model.
- In the multiple regression, $\hat\beta_1$ compares observations with the **same $x_2$**. In the simple regression, $x_2$ is ignored, so $\hat\beta_1$ also picks up part of whatever $x_2$ is doing.
idea: "Slope of $x_1$" and "slope of $x_1$ holding $x_2$ constant" answer two different questions, so they get two different numbers.
pitfall:
- They match only in the special case where $x_1$ and $x_2$ are exactly uncorrelated in the sample. That essentially never happens in observational data.

### box: 2 · One F test vs three t tests
key: true
question: To test whether **any** of three predictors has a linear association with Y, one test of $H_0: \beta_1 = \beta_2 = \beta_3 = 0$ and three separate tests of $H_0: \beta_k = 0$ are mathematically equivalent.
explain:
- **FALSE.** They're different procedures and can disagree.
- Three tests at 5% each give **more than** a 5% chance of at least one false rejection. The single F test keeps it at 5%.
idea: The two can also disagree the other way. With collinear predictors, the F test can reject while every individual t test fails to, because each t test asks what that predictor adds **on top of** the others.
walk:
- "Any of the predictors" → all slopes at once → **overall F test** (bottom line of `summary()`).
- "This predictor, given the others" → **t test** in that predictor's row.

### box: 3 · SSE when a predictor is added
question: The sum of squared residuals always decreases (or stays the same) when a predictor is added, even if that predictor isn't truly associated with Y in the population.
explain:
- **TRUE.** The bigger model can always copy the smaller one by setting the new slope to 0, so least squares never ends up with something worse.
- Consequence: $R^2$ never goes down when you add a predictor. That's why we compare models with **adjusted $R^2$** or an **F test**.

### box: 4 · VIF vs pairwise correlations
question: With more than two predictors, VIFs can reveal multicollinearity that pairwise relationships don't show.
explain:
- **TRUE.** If $x_3 \approx x_1 + x_2$, each pair can look only moderately correlated, but together $x_1$ and $x_2$ determine $x_3$.
- The VIF for $x_k$ measures how well **all the other predictors together** explain $x_k$, so it catches this.
idea: `pairs()` and `cor()` look at two variables at a time. VIF looks at the whole group.

### box: 5 · What adjusted R² adjusts for
key: true
question: Adjusted $R^2$ "adjusts" $R^2$ to account for the additional uncertainty that comes from correlation between predictors.
explain:
- **FALSE.** It adjusts for the **number of predictors**, since ordinary $R^2$ never goes down when you add one.
- Correlation between predictors is **collinearity**, and the tool for that is the **VIF**.
pitfall:
- The first half of the sentence sounds right. The false part is the *reason* given at the end, so read true/false statements all the way through.

### box: 6 · What an interaction term does
question: With quantitative $X_1$ and categorical $X_2$, an interaction lets the slope of $X_1$ differ by category. Without it, the lines for each category are forced to be parallel.
explain:
- **TRUE.** Without an interaction, the categories can only differ in their **intercepts** (same slope → parallel lines).
- With the interaction, each category gets its own intercept **and** its own slope.

### box: 7 · Good fit in logistic regression
question: If a logistic regression fits well, the observed frequency of success among subjects with similar X should be close to the predicted probabilities.
explain:
- **TRUE.** This is **calibration**: among people with $\hat p \approx 0.7$, about 70% should have $Y = 1$.
idea: A single 0/1 outcome can't be "close to" 0.7, so you check the predictions on **groups** of similar subjects.

### box: 8 · ACF vs PACF for choosing the order
key: true
question: Correlograms of the autocorrelation and partial autocorrelation can both indicate sequential dependence, but the partial autocorrelation is more useful for choosing the order of an autoregressive model.
explain:
- **TRUE.** For an AR(p) model, the **partial** autocorrelations cut off after lag $p$: outside the dashed lines through lag $p$, inside them after.
- The regular autocorrelations just trail off, because $Y_t$ is linked to $Y_{t-2}$ *through* $Y_{t-1}$ even in an AR(1) model.

### box: 9 · Correlated errors outside time series
question: Correlated errors can be a problem for data collected sequentially over time. This problem is specific to time series and doesn't arise in any other context.
explain:
- **FALSE.** The first sentence is fine; the second is wrong.
- **Grouped data** has the same problem: students at the same school, patients at the same hospital, repeated measurements on the same subject. Their errors can be correlated within each group ([L23](#L23), mixed effects models).
pitfall:
- Watch for absolute wording like "specific to" and "any other."

### box: 10 · Does GLS give the same estimates as OLS?
key: true
question: With correlated errors, generalized least squares gives the **same** estimated slope and intercept as OLS, but unlike OLS allows valid CIs and hypothesis tests.
explain:
- **FALSE.** The part about valid CIs and tests is right. The part about the **same** estimates is wrong.
- GLS minimizes a different expression, one that includes the error correlation, so its coefficients come out **somewhat different** ([L22](#L22) Example 1: slope 1.669 from GLS vs 1.742 from OLS).
pitfall:
- Both estimators are unbiased, so both are right *on average*. That isn't the same as giving the same numbers on one data set.

## Section 2 · Multiple choice

### box: 11 · Which point moves the slope more?
key: true
question: Which point, if removed, would likely have a larger effect on the estimated slope? (a) point A (b) point B (c) not enough information. [![Scatter plot: most points have x between 0 and 5 and y between 1 and 3.5, rising gently. Point A is at about x = 2.5, y = 6. Point B is at about x = 9, y = 1.5.](img/practice/exam2-q11-scatter.png)](img/practice/exam2-q11-scatter.png)
explain:
- **(b) point B.** Its x value (about 9) is far from the rest of the data, so it's a **leverage point**, and it sits well below where the other points' trend would put it.
- **Point A** is a **y outlier**: a typical x (about 2.5) with an unusual y. It mostly inflates $\hat\sigma$ and barely tilts the line.
idea: Picture a seesaw balanced at $\bar x$. Pushing near the middle (A) hardly tilts it. Pushing at the far end (B) swings it.
pitfall:
- Picking A because it looks more extreme. For the **slope**, what matters most is distance from $\bar x$, not height.

### box: 12 · Consequence of correlation 0.9
question: The sample correlation between $X_1$ and $X_2$ is 0.9. The least squares estimators $\hat\beta_1$ and $\hat\beta_2$ (a) cannot be calculated (b) are not valid (c) have high variance.
explain:
- **(c) high variance.** The two predictors mostly move together, so it's hard to separate their effects, and the estimates swing a lot from sample to sample.
- (a) happens only with **exact** collinearity (correlation ±1), where R prints `NA`.
- (b) is wrong because the estimators are still unbiased. They're imprecise, not invalid.
idea: With two predictors, $\text{VIF} = \frac{1}{1 - 0.9^2} \approx 5.3$, so each standard error is about $\sqrt{5.3} \approx 2.3$ times bigger than it would be with uncorrelated predictors. (You don't need this formula for the exam.)

### box: 13 · Slope in a log–log model
key: true
question: $\log(\hat y) = \hat\beta_0 + \hat\beta_1\log(x)$. Which is accurate? (a) x differs by 3 → $\hat y$ differs by $3\hat\beta_1$ (b) x differs by 3 → $\hat y$ differs by a factor of $e^{\hat\beta_1}$ (c) x differs by a factor of 3 → $\hat y$ differs by a factor of $e^{3\hat\beta_1}$ (d) x differs by a factor of 3 → $\hat y$ differs by a factor of $3^{\hat\beta_1}$.
explain:
- **(d).** In a log–log model, **multiplying** x by $k$ goes with **multiplying** $\hat y$ by $k^{\hat\beta_1}$. Here $k = 3$.
walk:
- Compare $x$ and $3x$: $\log\hat y_2 - \log\hat y_1 = \hat\beta_1[\log(3x) - \log(x)] = \hat\beta_1\log 3$.
- Exponentiate: $\frac{\hat y_2}{\hat y_1} = e^{\hat\beta_1\log 3} = 3^{\hat\beta_1}$.
- $\log(x)$ in the model → multiplicative change in x, which rules out (a) and (b). $\log(y)$ in the model → multiplicative change in y.
pitfall:
- (c) $e^{3\hat\beta_1}$ is the answer for a different model: $\log(\hat y) = \hat\beta_0 + \hat\beta_1 x$, when x differs by 3 **units**.

### box: 14 · Plugging in an indicator with an interaction
key: true
question: $\hat y = -1.84 + 0.53x_1 + 1.79x_2 - 0.003x_1x_2$, with y = birthweight (lb), $x_1$ = mother's age, $x_2 = 1$ if she received prenatal care. Equation for mothers **with** prenatal care?
explain:
- **(c) $\hat y = -0.05 + 0.527x_1$.**
walk:
- Set $x_2 = 1$ **everywhere**: $\hat y = -1.84 + 0.53x_1 + 1.79(1) - 0.003x_1(1)$.
- Combine the constants: $-1.84 + 1.79 = -0.05$.
- Combine the $x_1$ terms: $0.53 - 0.003 = 0.527$.
pitfall:
- (a) $-1.84 + 0.53x_1$ is the line for $x_2 = 0$ (no prenatal care).
- Changing the intercept but forgetting that the interaction also changes the **slope**.

### box: 15 · Comparing with the age-only model
question: Which tool(s) could compare the model above with one that uses only mother's age? (a) F test or adjusted $R^2$ (b) F test only (c) adjusted $R^2$ only (d) neither.
explain:
- **(a) either one.**
- **F test:** works because the models are **nested**. Setting $\beta_2 = \beta_3 = 0$ in the bigger model gives the age-only model, so test $H_0: \beta_2 = \beta_3 = 0$ with `anova(reduced, full)`.
- **Adjusted $R^2$:** works for models with different numbers of predictors, nested or not. The higher one is preferred.
pitfall:
- Plain $R^2$ would not work: it always favors the bigger model.
- Dropping prenatal care removes **two** terms ($x_2$ and $x_1x_2$), so one t test from `summary()` isn't enough.

## Section 3 · Free response

### box: 1 · "No significant association" between age and cost
key: true
question: $\text{cost} = \beta_0 + \beta_1\,\text{size} + \beta_2\,\text{age} + \varepsilon$. Agree or disagree: "If we fail to reject $H_0: \beta_2 = 0$, we can conclude there is no significant association between building age and rental cost."
explain:
- **Disagree.** We could only conclude there is no significant **linear** association **after accounting for size**, i.e. among buildings of the same size.
- The official key says the role of the other predictor (size) is **essential** to the answer. Pointing out that a **non-linear** association is still possible is a fair extra.
idea: Age could be clearly related to cost on its own, for example if older buildings tend to be smaller. Once size is in the model, age may have nothing left to add.
pitfall:
- Writing only "fail to reject doesn't prove $H_0$." That's true, but it misses the point the question is after: the **other predictor**.

### box: 2 · What to do with an outlier
question: You're fitting a linear regression of Y on X and the data contain an outlier. How would you proceed?
explain:
- **If it's obviously a mistake** (e.g. an impossible value), we could remove it.
- **Otherwise, don't remove it.** Fit two models, one to the full data and one without the outlier, and **compare** them to see how much impact the outlier has.
pitfall:
- "Remove it because it's far from the line." Being unusual isn't a reason to delete a real observation.
- "Keep it" with no next step. The comparison of the two fits is part of the answer.

### box: 3 · Region coded 1, 2, 3, 4
question: Predicting number of tree species, with $X_1$ = 1 if Northeast, 2 if South, 3 if Midwest, 4 if West. Why is this a flawed approach?
explain:
- **It forces an order.** Region has no natural ordering, but one slope on $X_1$ makes the predictions go steadily up (or down) from Northeast to South to Midwest to West.
- **It forces equal gaps.** Each step between "adjacent" regions changes the prediction by the same amount, $\hat\beta_1$, and there's no reason to expect that.
- Both statements are "holding any other predictors constant."
idea: The numbers 1–4 are just labels, but the model treats them as amounts: West becomes "four times" Northeast.
walk:
- **The fix** (not asked, but a natural follow-up): 4 categories → **3 indicator variables**, e.g. South, Midwest and West, with Northeast as the baseline.
- Each region then gets its own average, with no forced order or spacing.

### box: 4(a) · Logistic intercept: −0.40
key: true
question: Logistic regression of collision (1 = had a collision this year) on years of experience. State the interpretation of the value −0.40.
code:
```
# Output printed on the exam
#>             Estimate Std. Error z value Pr(>|z|)
#> (Intercept)    -0.40      0.074  -5.405 6.47e-08
#> experience     -0.08      0.028  -2.424    0.015
```
explain:
- "For a driver with **no experience**, we estimate the probability of a collision in a given year is $\frac{e^{-0.4}}{1 + e^{-0.4}} \approx 0.401$, i.e. **40.1%**."
rknow:
- `(Intercept)` :: log odds of a collision when experience = 0
- `experience` :: change in the **log odds** for one more year of experience
- `z value` :: Estimate ÷ Std. Error. The experience row is inconsistent as printed: −0.08/0.028 = −2.86, not −2.424
- `Pr(>|z|)` :: **two-sided** p-value for $H_0: \beta = 0$
walk:
- −0.40 is on the **log odds** scale, at $x = 0$.
- $e^{-0.40} \approx 0.670$ are the **odds**.
- Odds → probability: $\frac{0.670}{1 + 0.670} \approx 0.401$.
pitfall:
- "The probability of a collision is −0.40." A probability can't be negative.
- Stopping at $e^{-0.4} = 0.67$ and calling it a probability. That's the odds.

### box: 4(b) · Is "more experience, fewer collisions" reasonable?
question: Structurally, the model assumes the drivers with the most experience have the lowest probability of a collision. Does that seem reasonable?
explain:
- **Reasonable up to a point.** At the very upper end, extremely elderly drivers probably have a **higher** probability of a collision, unlike what the model assumes.
idea: A logistic curve in one x can only go steadily up or steadily down. It can't go down and then back up. That's the **logistic shape** assumption from [L20](#L20).

### box: 4(c) · Interpreting the coefficient for experience
key: true
question: Describe the interpretation of the estimated coefficient for experience, in context.
explain:
- "For drivers with a **one-year difference** in experience, we estimate that the more experienced driver has $e^{-0.08} \approx 0.92$ **times the odds** of a collision."
- Equivalently: the estimated odds of a collision are about **8% lower** for the more experienced driver.
walk:
- $e^{-0.08} = 0.923$, so the percent difference is $(0.923 - 1) \times 100\% \approx -8\%$.
- Negative coefficient → factor below 1 → **lower** odds.
pitfall:
- "8% lower **probability**." It's the **odds**.
- "One more year of experience **lowers** the odds." This is observational data, so compare two drivers instead of describing a cause.

### box: 4(d) · Where is the probability 50%?
key: true
question: For what x does the model predict a 50% probability of a collision? Comment on what this means in context.
explain:
- $x = -5$ years of experience.
- Negative experience is impossible, so in practice the estimated probability of a collision is **less than 50% for all drivers**.
walk:
- Probability 0.5 → log odds $\log\frac{0.5}{1 - 0.5} = \log 1 = 0$.
- Solve $0 = -0.40 - 0.08x$ → $x = -0.40/0.08 = -5$.
- Sanity check: the curve falls as x grows, and at $x = 0$ it's already down to 40.1%.
pitfall:
- Dropping a sign and answering +5. Check it: at $x = 5$ the log odds are $-0.8$, which is a probability of about 31%.

### box: 5(a) · Ten-year-old sedans
key: true
question: $\text{Efficiency} = \beta_0 + \beta_1\,\text{SUV} + \beta_2\,\text{truck} + \beta_3\,\text{Age} + \varepsilon$, from 80 vehicles (sedans, SUVs, trucks). Estimated average fuel efficiency for ten-year-old sedans?
code:
```
# Output printed on the exam
#>             Estimate Std. Error t value Pr(>|t|)
#> (Intercept)     30.2       3.71    8.14 5.94e-12
#> SUV             -7.7       2.01   -3.83 2.62e-4
#> truck          -13.1       3.22   -4.07 1.14e-4
#> Age             0.32      0.149    2.15    0.035
```
explain:
- Sedan is the **baseline**: SUV = 0 and truck = 0.
- $30.2 + 0.32(10) =$ **33.4 miles per gallon.**
rknow:
- `(Intercept)` :: estimated average mpg for the baseline (a sedan) at Age = 0
- `SUV`, `truck` :: estimated difference in average mpg from a **sedan** of the same age
- `Age` :: estimated difference in average mpg for a one-year difference in age, among vehicles of the same type
- `Pr(>|t|)` :: **two-sided** p-value for that row, df = $80 - 3 - 1 = 76$
pitfall:
- Looking for a "sedan" row. The baseline never gets one; it's built into the intercept.

### box: 5(b) · SUVs vs trucks of the same age
key: true
question: For vehicles of the same age, what is the estimated difference in average fuel efficiency between SUVs and trucks?
explain:
- $-7.7 - (-13.1) =$ **5.4.** "On average, we estimate SUVs get **5.4 more miles per gallon** than trucks of the same age."
walk:
- SUV: $30.2 - 7.7 + 0.32\,\text{Age} = 22.5 + 0.32\,\text{Age}$.
- Truck: $30.2 - 13.1 + 0.32\,\text{Age} = 17.1 + 0.32\,\text{Age}$.
- Same age → the age terms cancel: $22.5 - 17.1 = 5.4$.
pitfall:
- Answering 7.7 or 13.1. Those compare each type with **sedans**.
- Claiming this difference is "significant." No row tests SUV vs truck; you'd refit with SUV or truck as the baseline.

### box: 5(c) · Hypotheses for age
question: State the null and alternative hypotheses for testing whether fuel efficiency differs significantly according to age, among vehicles of the same type.
explain:
- $H_0: \beta_3 = 0$ vs $H_a: \beta_3 \ne 0$.
- "Among vehicles of the same type" = holding SUV and truck constant, which is exactly what $\beta_3$ measures in this model.
- "Differs" gives no direction → **two-sided**.
pitfall:
- Writing $\hat\beta_3$. Hypotheses are about the **population** coefficient, with no hat.

### box: 5(d) · Conclusion about age
key: true
question: Based on the output, what would your conclusion be?
explain:
- Use the `Age` row: p = **0.035**. The question gives no threshold, so state one. At the 5% level, 0.035 < 0.05 → **reject $H_0$**.
- "We conclude that fuel efficiency **does differ based on age**, among vehicles of the same type."
idea: The printed p-value is already two-sided and so is $H_a$, so use it as is. Don't halve or double it.
pitfall:
- Leaving out "among vehicles of the same type."
- Not naming the level. At 1%, you'd fail to reject.
- Assuming older means worse. The estimate is **positive**: in these data, vehicles one year older average 0.32 mpg **more**, comparing the same type.
