---
id: PE3
num: 3
label: Harder practice
title: Model fit, tests and outliers: harder Section 3 practice
pdf: assignments/exam2-harder-practice.pdf
pdflabel: Blank version to print
pdfsub: questions only, no answers
lectures: L11, L12, L14, L15, L16, L17, L18, L20, L21, L22
data:
topics: which test to use, t test vs F test, overall F test, partial F test, adjusted R², collinearity, VIF, y outlier, leverage point, residual plots, interaction test, deviance, chi-squared test, calibration, GLS, forecasting
summary: Seven multi-part problems in the style of Section 3 of the Exam 2 practice questions, but harder. **These are not from the professor.** They were written for this site from the L11–L22 notes, and all the data are made up. Start with the cheat sheet, then do the blank PDF on paper, then check here.
---

=== big picture ===

## Cheat sheet: which tool answers which question

[**Print it, front and back**](assignments/which-test-cheat-sheet.pdf). Find the question in the first column, then read across.

| The question asks… | Use | $H_0$ | Where to look | A small p-value means |
|---|---|---|---|---|
| Does **this one** predictor help, given the others? | t test (lm), z test (glm) | $\beta_k = 0$ | its row in `summary()` | $x_k$ is associated with y among observations with the same values of the other predictors |
| Is the **whole** linear model useful? | overall F | all slopes $= 0$ | last line of `summary()` | **at least one** predictor helps; doesn't say which |
| Does a **group** of predictors add anything? Does a 3+ level category matter? | partial F | those $\beta$'s $= 0$ | `anova(reduced, full)` | at least one of them adds information beyond the reduced model |
| Does the **slope** differ by group? | t test on the interaction | $\beta_3 = 0$ | `x:group` row | the $x$–$y$ relationship depends on the group |
| Does the group matter **at all** in an interaction model? | partial F (2 terms) | $\beta_2 = \beta_3 = 0$ | `anova(lm(y~x), lm(y~x*group))` | the lines differ in intercept, slope or both |
| Is the **whole logistic** model useful? | $\chi^2$ vs null model | all slopes $= 0$ | null deviance − model deviance | at least one predictor helps predict $P(Y=1)$ |
| Does a **group** add to a logistic model? | $\chi^2$, nested | those $\beta$'s $= 0$ | deviance(reduced) − deviance(full) | at least one improves prediction, given the others |
| Which model is better, **nested or not**? | adjusted $R^2$ | not a test | `summary()` | (no p-value) higher is better |
| Do predicted probabilities **match reality**? | calibration | not a test | $\hat p$ vs fraction with $Y=1$ | (no p-value) close match = calibrated |
| Are the predictors **redundant**? | VIF | not a test | `vif(model)` | (no p-value) above 5 or 10 is a warning |
| How many lags? | partial correlogram | not a test | last bar outside the dashed lines | (no p-value) cuts off after lag p → AR(p) |

:::formula The two "compare models" statistics
$$F = \frac{(\text{RSS}_{red} - \text{RSS}_{full})/(df_{red} - df_{full})}{\text{RSS}_{full}/df_{full}} \qquad\qquad \chi^2 = \text{deviance}_{red} - \text{deviance}_{full},\quad df = df_{red} - df_{full}$$
Residual df $= n - p - 1$. Both need **nested** models: the reduced model is the full one with some $\beta$'s set to 0. F has two df; $\chi^2$ has one.
:::

## When you add a predictor

| | What happens |
|---|---|
| RSS, deviance | go **down or stay the same**, always |
| $R^2$ | goes **up or stays the same**, always |
| adjusted $R^2$, $\hat\sigma$ | can go **either way** |
| other coefficients, their SEs and p-values | can change a lot |

## What you see → what breaks → what to do

| What you see | Problem | Estimates OK? | Tests and CIs OK? | What to do |
|---|---|---|---|---|
| curve in the residuals | linearity | **no** | no | transform x and/or y |
| fan shape | non-constant variance | yes | **no** | try transforming y |
| histogram or Q-Q plot not Normal | Normality | yes | large n: about right, **except PIs** | transform; be careful with small n |
| runs of + and − in time order | correlated errors | yes | **no** | add a missing predictor, or GLS |
| big SEs, high VIF | collinearity | yes, but imprecise | valid, low power | drop or combine predictors |
| unusual **y**, typical x | y outlier | barely move | $\hat\sigma$ ↑, CIs wider, p larger | delete **only** if it's an error; otherwise compare fits |
| unusual **x** | leverage point | slope can move a lot | can change a lot | same as for a y outlier |

## Logistic regression: how to interpret the numbers

Example: estimated log odds of a collision $= -0.40 - 0.08\,\text{experience}$.

| Scale | Formula | Possible values | 50% chance is | Example at 5 years |
|---|---|---|---|---|
| **Log odds** (logit) | $\hat\beta_0 + \hat\beta_1 x$ | any number | 0 | $-0.40 - 0.08(5) = -0.80$ |
| **Odds** | $e^{\hat\beta_0 + \hat\beta_1 x}$ | 0 and up | 1 | $e^{-0.80} \approx 0.449$ |
| **Probability** | $\dfrac{\text{odds}}{1 + \text{odds}}$ | 0 to 1 | 0.5 | $\dfrac{0.449}{1.449} \approx 0.31$ |

| The question says… | Do this | Word it as |
|---|---|---|
| "Interpret the **intercept**" | $\dfrac{e^{\hat\beta_0}}{1 + e^{\hat\beta_0}}$ | "For a driver with **0** years of experience, we estimate a 40.1% **probability** of a collision." |
| "Interpret the **coefficient**" | $e^{\hat\beta_1}$ | "For two drivers one year apart in experience, the more experienced one has 0.92 **times the odds** of a collision." |
| "…for a difference of **k** units" | $e^{k\hat\beta_1}$ | 10 years: $e^{-0.8} \approx 0.45$ times the odds |
| "What's the **probability** at x = …?" | log odds → odds → probability | "We estimate a 31% **probability**…" |
| "At what x is the **probability** p?" | set $\log\left(\dfrac{p}{1-p}\right) = \hat\beta_0 + \hat\beta_1 x$, solve | for 50%, the left side is $\log(1) = 0$ |

| $e^{\hat\beta_1}$ | "times the odds" | "percent" version: subtract 1 first |
|---|---|---|
| below 1 (negative $\hat\beta_1$), e.g. 0.92 | "0.92 times the odds" | $0.92 - 1 = -0.08$ → "8% **lower** odds" |
| above 1 (positive $\hat\beta_1$), e.g. 1.25 | "1.25 times the odds" | $1.25 - 1 = 0.25$ → "25% **higher** odds" |

:::tip Check your sentence before moving on
1. **Who is compared?** Two subjects one unit of x apart, or one subject at a specific x.
2. **Right word?** Coefficient → **odds**. Intercept or specific x → **probability**.
3. **Right direction?** Negative coefficient → lower. Positive → higher.
4. **Percent?** Subtract 1 first. 0.92 means 8% lower, **not** 92% lower.
5. **Other predictors in the model?** Add "with the same [other predictors]."
:::

=== problems ===

## Problem 1 · Apartment rents

### box: 1(a) · Overall F test
key: true
question: For 64 apartments: rent (\$ per month), dist (miles from downtown), bed (bedrooms), sqft (square feet). What does the last line of the output test? State the hypotheses and the conclusion.
code:
```
lm(rent ~ dist + bed + sqft)
#>             Estimate Std. Error t value Pr(>|t|)
#> (Intercept)  736.147    331.451   2.221   0.0301
#> dist         -56.553     20.105  -2.813   0.0066
#> bed          405.595    335.077   1.210   0.2309
#> sqft           0.562      1.111   0.506   0.6146
#>
#> Residual standard error: 446.9 on 60 df
#> Multiple R-squared: 0.7299, Adjusted: 0.7164
#> F-statistic: 54.06 on 3 and 60 DF, p < 2.2e-16
```
explain:
- $H_0: \beta_1 = \beta_2 = \beta_3 = 0$ vs $H_a$: at least one $\beta_k \ne 0$.
- p < 2.2e-16 → reject $H_0$. **At least one** of distance, bedrooms and square footage has a linear association with rent.
pitfall:
- "All three predictors are significant." The F test never says that.
- Putting $\beta_0$ in $H_0$. The intercept isn't tested.

### box: 1(b) · Compute a partial F
key: true
question: A classmate says "bed and sqft both have large p-values, so drop them both." Use the output to test that. Find the F statistic and its df, then respond.
code:
```
anova(lm(rent ~ dist), lm(rent ~ dist + bed + sqft))
#> Model 1: rent ~ dist
#> Model 2: rent ~ dist + bed + sqft
#>   Res.Df      RSS Df Sum of Sq   F   Pr(>F)
#> 1     62 40923815
#> 2     60 11982887  2  28940928   ?  < 2.2e-16
```
explain:
- $F = \dfrac{28940928/2}{11982887/60} = \dfrac{14470464}{199715} \approx$ **72.5** on **2 and 60** df.
- p < 2.2e-16 → reject $H_0: \beta_{bed} = \beta_{sqft} = 0$. At least one of them adds information about rent beyond distance, so dropping **both** is wrong.
idea: Each t test asks "can I drop this one **if I keep the other**?" The partial F asks "can I drop **both**?" Two yeses to the first question don't make a yes to the second.
pitfall:
- Dividing by $\text{RSS}_{red}/62$. The denominator always uses the **full** model.

### box: 1(c) · Why the t tests and F test disagree
key: true
question: The correlation between bed and sqft is 0.99, and the VIFs are 1.0 (dist), 50.0 (bed) and 49.9 (sqft). Explain how bed and sqft can each have a large p-value when the partial F test is so significant. Is the model useless for predicting rent?
explain:
- Bed and sqft carry almost the **same information** (collinearity). Holding one fixed, the other barely varies, so each slope has a huge standard error, a small t and a large p-value.
- Together they explain a lot, which is what the F test picks up.
- **Not useless.** Predictions are fine for apartments like these ($R^2 = 0.73$). What you can't trust is the separate effect of each one.
pitfall:
- "The estimates are invalid." They're unbiased, just imprecise.

### box: 1(d) · Choosing a model
question: Dropping only sqft gives $R^2 = 0.7288$ and adjusted $R^2 = 0.7199$. The bed slope becomes 573.46 with SE 47.39. Which model would you choose? Why did $R^2$ fall while adjusted $R^2$ rose? What happened to the bed slope?
explain:
- Choose **rent ~ dist + bed**: adjusted $R^2$ is higher (0.7199 vs 0.7164) and the model is simpler.
- $R^2$ can **never rise** when a predictor is removed. Adjusted $R^2$ rose because sqft wasn't adding enough to pay for its degree of freedom.
- The bed SE fell from 335 to 47 because its near-copy is gone. The slope now means "one more bedroom, same distance," **without** holding square footage fixed, so it also includes the extra space that comes with a bedroom.

## Problem 2 · Two unusual points

### box: 2(a) · Classify P and Q
key: true
question: Salary (\$1000s) on years of experience for 32 employees; the line is fit to all 32. Using the plot **and** the table, classify P and Q and say what each one does to the fit. [![Salary against experience. Most points have 1 to 12 years and rise from about 45 to 76. P is at 6.5 years with a salary of 98. Q is at 27 years with a salary of 52, below the fitted line.](img/practice/pe3-outliers.png)](img/practice/pe3-outliers.png)
code:
```
#> Data used   slope  SE(slope)     t        p  sigma-hat     R2
#> all 32      0.738      0.386  1.91   0.0659      10.28  0.108
#> without P   0.767      0.263  2.91   0.0068       7.01  0.226
#> without Q   2.135      0.505  4.23   0.0002       8.68  0.381
```
explain:
- **P is a y outlier:** typical x, unusual y. Removing it barely changes the slope (0.738 → 0.767), but $\hat\sigma$ drops from 10.28 to 7.01.
- **Q is a leverage point:** x is far from the rest. Removing it nearly **triples** the slope (0.738 → 2.135).
walk:
- Slope column → who is tilting the line? Q.
- $\hat\sigma$ column → who is inflating the scatter? P, mostly.
pitfall:
- Judging only by vertical distance from the line. P has the bigger residual, but Q matters more for the slope.

### box: 2(b) · Why P changes the p-value
key: true
question: Removing P hardly changes the slope, yet the p-value falls from 0.066 to 0.007. Explain using the formula for the t statistic.
explain:
- $t = \hat\beta_1/\text{se}(\hat\beta_1)$ with $\text{se}(\hat\beta_1) = \sqrt{\hat\sigma^2/((n-1)S_x^2)}$.
- P's huge residual inflates $\hat\sigma$. Removing it shrinks $\hat\sigma$, so the SE falls (0.386 → 0.263), $t$ rises (1.91 → 2.91) and the p-value drops.
- The numerator barely moved. **All of the change is in the denominator.**

### box: 2(c) · "Delete it and it's significant"
key: true
question: A colleague wants to delete both points, "since then the slope is significant and $R^2$ is higher." P is a real executive and Q is a real long-time part-time employee. How do you respond?
explain:
- **Disagree.** Both are real observations, not mistakes or impossible values, so there's no justification for deleting them. A better p-value or $R^2$ is never a reason.
- Instead, **fit with and without** the points and report both, so readers can see how much the conclusion depends on them.
- In context, both suggest **missing predictors** (job level, full-time vs part-time). Adding those could explain the points instead of hiding them.
pitfall:
- "Always keep outliers" is also incomplete. If Q's 27 were a typo for 2.7, you could fix or remove it.

## Problem 3 · Residual plots

### box: 3(a) · Diagnose each plot
key: true
question: Four different linear regressions gave these residual plots. For each, name the violated assumption, if any. [![Plot 1: residuals positive at both ends and negative in the middle. Plot 2: spread grows as fitted values grow. Plot 3: residuals in weekly order form long runs above and below zero. Plot 4: even random scatter around zero.](img/practice/pe3-residuals.png)](img/practice/pe3-residuals.png)
explain:
- **Plot 1:** linearity (U shape).
- **Plot 2:** constant variance (fan).
- **Plot 3:** independence. Long runs of the same sign mean positively correlated errors.
- **Plot 4:** no apparent violation.
idea: Check the **center** first (does it curve?), then the **spread** (does it fan?), then the **order** (are there runs?).
pitfall:
- Judging Normality from these. You'd need a histogram or Q-Q plot of the residuals.

### box: 3(b) · What can you still trust?
key: true
question: For each plot, can you still trust (i) the estimated coefficients and (ii) the p-values and confidence intervals? Give one next step for each.
explain:
- **Plot 1:** neither. Transform x and/or y, then check again.
- **Plot 2:** coefficients yes, inference no. Try $\log y$ or $\sqrt y$. Transforming only x won't fix it.
- **Plot 3:** coefficients yes, inference no. Look for a missing predictor. If the errors still look correlated, check the partial correlogram and use GLS.
- **Plot 4:** both (as long as Normality also checks out).
idea: A linearity violation breaks everything. Violations of the **error** assumptions break only the inference.

### box: 3(c) · "But R² is 0.93"
question: The model behind Plot 1 has $R^2 = 0.93$ and an overall F p-value below 0.001. Your partner says the fit is clearly good. Respond.
explain:
- **Disagree.** $R^2$ and the F test say the line explains a lot of variation. Neither one checks whether a **line** is the right shape.
- The U shape shows the model is wrong in a predictable way: too low at both ends, too high in the middle. The F test's p-value also **assumes** linearity.
pitfall:
- Treating a significant F as proof that the assumptions hold. Check assumptions with plots, then trust the tests.

## Problem 4 · Tutoring and exam scores

### box: 4(a) · Write both lines
key: true
question: Exam score on hours studied and tutor (1 = tutored, 0 = not), n = 80. Write the fitted equation for each group and interpret 1.043.
code:
```
lm(score ~ hours * tutor)
#>             Estimate Std. Error t value Pr(>|t|)
#> (Intercept)   58.797      2.168  27.123   <2e-16
#> hours          1.393      0.293   4.751   <0.001
#> tutor          2.189      3.023   0.724   0.4713
#> hours:tutor    1.043      0.426   2.447   0.0167
#>
#> Residual standard error: 6.717 on 76 df
```
explain:
- **Not tutored:** $58.797 + 1.393\,\text{hours}$.
- **Tutored:** $(58.797 + 2.189) + (1.393 + 1.043)\,\text{hours} = 60.986 + 2.436\,\text{hours}$.
- **1.043 is the difference in slopes:** one more hour goes with 1.043 **more** additional points for tutored students than for students without a tutor.
pitfall:
- Calling 1.393 "the effect of an hour of studying." It's the slope for the **non-tutored** group only.

### box: 4(b) · The trap in the tutor row
key: true
question: A student reads the tutor row (p = 0.47) and concludes "tutoring makes no significant difference." What does that row actually test? Estimate the tutored vs not-tutored difference at 10 hours.
explain:
- It tests the difference between the groups **at 0 hours of studying** (the intercepts), and nothing else.
- At 10 hours: $2.189 + 1.043(10) =$ **12.6 points** higher for tutored students, on average.
- The significant interaction (p = 0.017) says the gap **depends on hours**, so no single row is "the" tutoring effect.

### box: 4(c) · Test whether tutoring matters at all
key: true
question: Which two models would you compare to test whether tutoring matters at all? RSS is 5170.2 (df 78) for the reduced model and 3429.3 (df 76) for the full one. Compute F, state its df, and conclude (p < 0.001).
explain:
- Reduced: score ~ hours. Full: score ~ hours * tutor. $H_0: \beta_{tutor} = \beta_{hours:tutor} = 0$.
- $F = \dfrac{(5170.2 - 3429.3)/2}{3429.3/76} = \dfrac{870.45}{45.12} \approx$ **19.3** on **2 and 76** df.
- Reject $H_0$. The relationship between hours and score differs between the groups, in intercept, slope or both.
pitfall:
- Comparing with score ~ hours + tutor. That tests only the interaction (1 df), the same question as the hours:tutor row.
- "Tutoring **causes** higher scores." Students chose whether to get a tutor.

## Problem 5 · Loan default (logistic)

### box: 5(a) · Is the model useful?
key: true
question: 400 borrowers, default = 1 or 0. Predictors: income (\$1000s), debt (\$1000s), late (late payments last year). Test whether the model is better than predicting the same probability for everyone. Give $H_0$, the statistic and the df (p < 0.001).
code:
```
glm(default ~ income + debt + late, family = "binomial")
#>             Estimate Std. Error z value Pr(>|z|)
#> (Intercept)  -0.8780     0.7395  -1.187   0.2351
#> income       -0.0208     0.0083  -2.501   0.0124
#> debt          0.0352     0.0245   1.434   0.1515
#> late          0.3309     0.1246   2.655   0.0079
#>
#>     Null deviance: 426.53 on 399 df
#> Residual deviance: 402.71 on 396 df
```
explain:
- $H_0: \beta_1 = \beta_2 = \beta_3 = 0$ (the null model) vs $H_a$: at least one $\ne 0$.
- $\chi^2 = 426.53 - 402.71 =$ **23.82** on $399 - 396 =$ **3** df.
- p < 0.001 → reject $H_0$. At least one of the three helps predict the probability of default.
pitfall:
- Looking for an F statistic or $R^2$. Logistic regression uses the **deviance**.
- Saying a deviance of 402.71 is "large, so the fit is bad." It has no meaning alone; compare it with another model's.

### box: 5(b) · Nested logistic models
key: true
question: The model with only income has residual deviance 412.10 on 398 df. Do debt and late payments, together, improve on it? Give the statistic, df and conclusion (p = 0.009).
explain:
- $H_0: \beta_{debt} = \beta_{late} = 0$.
- $\chi^2 = 412.10 - 402.71 =$ **9.39** on $398 - 396 =$ **2** df. p = 0.009 → reject $H_0$ at the 5% level.
- At least one of debt and late payments improves prediction of default **in a model that already includes income**.
idea: This is the partial F test's twin: deviance plays the role of RSS.
pitfall:
- Subtracting full − reduced and getting a negative number. The reduced model always has the larger (or equal) deviance.

### box: 5(c) · Interpret a \$10,000 difference
key: true
question: Interpret the income coefficient for a \$10,000 difference in income.
explain:
- Income is in \$1000s, so \$10,000 is **10 units**: $e^{-0.0208 \times 10} = e^{-0.208} \approx 0.81$.
- "Among borrowers with the **same debt and the same number of late payments**, we estimate that a borrower with \$10,000 more income has about 0.81 times the **odds** of default, i.e. about **19% lower odds**."
pitfall:
- $10 \times e^{-0.0208}$. Multiply **inside** the exponent.
- Forgetting "same debt and late payments," or saying "probability."

### box: 5(d) · Which model is calibrated?
key: true
question: Borrowers are split into 5 groups of 80 by predicted probability. Model A is the one above; Model B is a classmate's. Which is better calibrated, and what is wrong with the other one?
code:
```
#>          Model A                   Model B
#> group    avg p-hat  defaulted      avg p-hat  defaulted
#> 1        0.08       0.09           0.02       0.09
#> 2        0.14       0.13           0.08       0.13
#> 3        0.20       0.21           0.17       0.21
#> 4        0.28       0.30           0.30       0.30
#> 5        0.42       0.40           0.55       0.40
```
explain:
- **Model A is calibrated:** in every group, the predicted and observed rates are within about 2 percentage points.
- **Model B's predictions are too extreme:** too low for the safest borrowers (2% predicted, 9% defaulted) and too high for the riskiest (55% predicted, 40% defaulted).
pitfall:
- Expecting an exact match. Small gaps are just randomness.
- Comparing only the overall average. Both models average about 22%, so you have to look group by group.

## Problem 6 · Ice cream shop (time series)

### box: 6(a) · Should this be GLS?
key: true
question: Daily customers on temperature (°F) for 40 days in a row. The OLS residuals, in time order, form long runs above and below 0, and the partial autocorrelation is outside the dashed lines only at lag 1. Which inference from the OLS output can you use? What model would you fit, and what does 0.77 mean?
code:
```
#> OLS   slope 1.908  SE 0.383  95% CI (1.13, 2.68)
#>
#> gls(customers ~ temp, corr = corAR1(form = ~1))
#>             Value  Std.Error
#> (Intercept) 55.35     30.38
#> temp         1.712     0.439    95% CI (0.82, 2.60)
#> Phi: 0.77
```
explain:
- **None of the OLS inference.** The errors are correlated, so its SE and CI aren't valid. The OLS slope itself is still unbiased.
- Fit **GLS with AR(1) errors**, because the partial autocorrelation cuts off after lag 1.
- Phi $= \hat\rho = 0.77$: errors one day apart are strongly **positively** correlated.
- Conclusion from GLS: the CI (0.82, 2.60) doesn't include 0, so there's evidence that warmer days have more customers on average.
idea: Here OLS gives a **narrower** interval because it treats 40 correlated days as 40 independent pieces of information. That precision isn't real.
pitfall:
- "We need an AR(1) model **for customers**." The AR(1) structure is in the **errors** of the regression on temperature.

### box: 6(b) · Forecast tomorrow
key: true
question: On day 40 it was 61°F and the shop had 171 customers. Tomorrow's forecast is 64°F. Predict tomorrow's customers using the GLS model.
explain:
- About **174 customers**.
walk:
- Last residual: $\hat e_{40} = 171 - (55.35 + 1.712 \times 61) = 171 - 159.78 = 11.22$.
- Line at 64: $55.35 + 1.712 \times 64 = 164.92$.
- Add $\hat\rho\,\hat e_{40} = 0.77 \times 11.22 = 8.64$: $164.92 + 8.64 = 173.56$.
pitfall:
- Stopping at 164.9. Day 40 was busier than the line predicts, and errors are positively correlated, so expect tomorrow to run high too.
- Adding the whole residual (11.22) instead of $\hat\rho$ times it.

### box: 6(c) · When the order means nothing
question: Another student sorts a survey of 40 unrelated shops by number of customers, sees long runs in the residuals, and fits GLS with AR(1) errors. Is that right?
explain:
- **No.** The runs come from the **sorting**. The shops have no time order, so "one step apart" means nothing.
- Correlation between neighboring rows only matters when the row order is meaningful, like time or location.

## Problem 7 · Name the test

### box: 7(a) · Linear regression
key: true
question: $y$ = birthweight; $x$ = mother's age; region has 4 levels. Name the test, its $H_0$ and its df (n = 200): (i) Does region matter, given age (no interaction)? (ii) Is the age slope different across regions? (iii) Is age useful, given region (no interaction)?
explain:
- **(i) Partial F:** 4 levels → **3 indicators**, $H_0$: all three $= 0$. Reduced: y ~ age. df = 3 and $200 - 4 - 1 = 195$.
- **(ii) Partial F:** **3 interaction terms**, $H_0$: all three $= 0$. Reduced: y ~ age + region. df = 3 and $200 - 7 - 1 = 192$.
- **(iii) t test** on the age row, $H_0: \beta_{age} = 0$, df = 195.
idea: Count how many $\beta$'s are in $H_0$. **One** → t (or z) test. **More than one** → F (linear) or $\chi^2$ (logistic).
pitfall:
- Using one region row's t test for (i). It only compares that region with the baseline.

### box: 7(b) · Mixed bag
key: true
question: Which tool? (i) Compare price ~ food + service with price ~ food + decor. (ii) y is pass/fail; do two extra predictors help? (iii) Do people with a predicted 70% chance really pass 70% of the time? (iv) Overall F is significant but no t test is; why? (v) Is the slope **positive**? The row says Estimate = 1.2, Pr(>|t|) = 0.08.
explain:
- **(i) Adjusted $R^2$.** The models aren't nested, so no F test.
- **(ii) $\chi^2$ test** on the drop in deviance, df = 2.
- **(iii) Calibration.**
- **(iv) VIF**, to check for collinearity.
- **(v) One-sided t test.** The estimate is positive, matching $H_a$, so p = $0.08/2 =$ **0.04**.
pitfall:
- For (v), if the estimate had been **negative**, the one-sided p-value would be $1 - 0.04 = 0.96$, not 0.04.
