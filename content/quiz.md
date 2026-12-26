## Logistic regression · L19–L20

### num
If $p = 0.8$, what are the odds and the log odds?
answer: odds $= 0.8/0.2 = 4$ ("4 to 1"); log odds $= \log 4 \approx 1.386$.
why: Odds $= p/(1-p)$, then take the natural log. $p > 0.5$ always gives positive log odds.

### num
The odds of an event are 3. What is the probability?
answer: $p = \frac{3}{1 + 3} = 0.75$.
why: Invert odds $= p/(1-p)$: $p = \text{odds}/(1 + \text{odds})$. Odds of 3 means 3 successes per 1 failure, so 3 out of 4.

### mc C ★
HS graduation model: $\log\frac{\hat p}{1-\hat p} = -1 + 0.05x$, $x$ = parents' income in \$1000s. Which is the best interpretation of $\hat\beta_1 = 0.05$?
- a) Each extra \$1000 raises the probability of graduating by 0.05.
- b) Each extra \$1000 raises the probability of graduating by 5.1%.
- c) For kids whose family incomes differ by \$1000, we expect their odds of graduating to differ by a multiplicative factor of $e^{0.05} \approx 1.051$.
- d) For kids whose family incomes differ by \$1000, we expect their odds of graduating to differ by 0.05.
why: $\hat\beta_1$ is additive on the **log odds**; on the **odds** it's the factor $e^{\hat\beta_1}$ (L19 p. 12). (a) and (b) talk about probability, which doesn't change by a constant amount; (d) confuses log odds with odds.

### num
Same model, $\log\frac{\hat p}{1-\hat p} = -1 + 0.05x$. What is the predicted probability of graduating when parents' income is 0?
answer: $\frac{e^{-1}}{1 + e^{-1}} \approx 0.27$, a 27% probability.
why: At $x = 0$ the log odds are $\hat\beta_0 = -1$. The intercept itself is **not** the probability; convert with $e^{\eta}/(1 + e^{\eta})$.

### num
Same model. At what income do we predict a 50/50 chance of graduating?
answer: $x = 20$, i.e. \$20,000.
why: $p = 0.5$ ↔ odds 1 ↔ log odds 0. Solve $0 = -1 + 0.05x$.

### num ★
Same model. What income difference doubles the predicted odds of graduating?
answer: $d = \log(2)/0.05 \approx 13.9$, about \$13,900.
why: A difference of $d$ multiplies the odds by $e^{\hat\beta_1 d}$. Set $e^{0.05d} = 2$ and take logs. It isn't $2/0.05$ or "double the income."

### num ★
Same model. Above what income do we predict at least a 95% probability of graduating?
answer: $\log(0.95/0.05) = \log 19 \approx 2.94 \approx 3$, so $3 = 0.05x - 1$ → $x \approx 80$ (exactly 78.9), about \$80,000.
why: Convert the probability to log odds, set it equal to $\hat\beta_0 + \hat\beta_1 x$, solve for $x$. The notes round $\log 19$ to 3.

### num
Self-esteem model with $x_1$ = reading score, $x_2$ = income (\$1000s): $\hat\beta_1 = 0.1$. Interpret it.
answer: Among people with the **same income**, a person with 1 more reading point has odds of high self-esteem about $e^{0.1} \approx 1.11$ times as large: about 11% higher odds (10.5% exactly).
why: Multiple predictors add "among people with the same [other predictors]." The factor is still $e^{\hat\beta_k}$.

### num ★
A logistic model has $\hat\beta_1 = -0.2$. By what factor do the odds of $Y = 1$ differ for a 1-unit difference in $x$? Describe it as a percent.
answer: $e^{-0.2} \approx 0.819$: about **18% lower** odds.
why: A negative $\hat\beta_1$ gives a factor below 1. Percent change $= (0.819 - 1) \times 100\% \approx -18\%$. A negative multiplier would mean you forgot to exponentiate.

### mc B
In R, `predict(model1, newdata = data.frame(reading = 18))` prints `1.106332`. What is this number?
- a) The predicted probability (it's above 1 because of rounding).
- b) The predicted log odds, $\hat\beta_0 + \hat\beta_1(18)$.
- c) The predicted odds.
- d) The predicted Y value.
why: R's `predict()` returns the log odds by default. Add `type = "response"` for the probability: 0.751. (Python's `.predict()` gives the probability by default.)

### num
`model1`: (Intercept) $-0.9032$, reading $0.1116$. What is the predicted probability of high self-esteem at reading = 10?
answer: log odds $= -0.9032 + 0.1116(10) = 0.213$; $p = \frac{e^{0.213}}{1 + e^{0.213}} \approx 0.553$, about 55%.
why: Plug into the linear part, then convert log odds → probability. Matches `predict(..., type = "response")` = 0.5531.

### mc D
Which relationship can logistic regression (one predictor $x$) **not** describe?
- a) $P(Y = 1)$ rises steadily with $x$.
- b) $P(Y = 1)$ falls steadily with $x$.
- c) $P(Y = 1)$ is almost flat in $x$.
- d) $P(Y = 1)$ rises with $x$ and then falls (passing a driving test vs age).
why: The logistic curve is strictly increasing ($\beta_1 > 0$) or strictly decreasing ($\beta_1 < 0$) over all $x$. Up-then-down breaks the shape assumption (L20).

### tf F
Logistic regression assumes the error terms are independent and normally distributed.
why: There is no error term. It assumes the $Y$ values are independent **given $x$** (L20).

### num ★
`anova(model1, test = "Chisq")`: NULL Resid. Dev 3508.3 on 2583 df; reading Resid. Dev 3431.0 on 2582 df. Give the test statistic, df and conclusion.
answer: Test statistic $= 3508.3 - 3431.0 = 77.2$ on df $= 2583 - 2582 = 1$; p $< 2.2 \times 10^{-16}$ → reject $H_0: \beta_1 = 0$. Reading score is useful for predicting high self-esteem.
why: Test vs null model: null deviance − model deviance, $\chi^2$ with df = number of predictors.

### num ★
Reduced model (reading) deviance 3431.0 on 2582 df; full model (reading + word + math) 3424.1 on 2580 df; p = 0.0318. Test statistic, df, and conclusion at α = 0.05?
answer: $3431.0 - 3424.1 = 6.90$ on $2582 - 2580 = 2$ df; p = 0.032 < 0.05 → reject $H_0: \beta_{\text{word}} = \beta_{\text{math}} = 0$. Word, math, or both significantly improve prediction of high self-esteem **in a model that already includes reading**.
why: Nested test: deviance(reduced) − deviance(full), $\chi^2$ with df = df(reduced) − df(full). It doesn't say **which** of the two helps.

### mc A ★
In the full model, `word` has Estimate 0.0167 and Pr(>|z|) = 0.0863. What is the p-value for $H_a: \beta_{\text{word}} > 0$?
- a) 0.043
- b) 0.0863
- c) 0.173
- d) 0.957
why: `Pr(>|z|)` is **two-sided**. The estimate is positive, matching $H_a$, so halve it: $0.0863/2 = 0.043$, which rejects at 0.05 even though the two-sided test doesn't. If the estimate had the wrong sign, the one-sided p-value would be $1 - 0.0863/2 = 0.957$.

### tf F
We judge how well a logistic regression fits by its $R^2$; a bigger deviance means a better fit.
why: Neither. We don't use $R^2$; we use the deviance, and **smaller** deviance = better fit.

### num
A model predicts $\hat p \approx 0.55$ at reading = 10. Of the 187 people with reading = 10, 57% had high self-esteem. What does this check, and what's the verdict?
answer: Calibration. 55% predicted vs 57% observed: close, so the model looks calibrated at reading = 10.
why: Calibrated means predicted probabilities ≈ observed frequencies of $Y = 1$. They won't match exactly (randomness). With few repeated $x$ values, bucket the $\hat p_i$ into deciles instead.

## Drills · Model fit and tests

### mc C
`anova(lm(y ~ x1), lm(y ~ x1 + x2 + x3))` tests which null hypothesis?
- a) $\beta_1 = \beta_2 = \beta_3 = 0$
- b) $\beta_1 = 0$
- c) $\beta_2 = \beta_3 = 0$
- d) $\beta_2 = \beta_3$
why: $H_0$ sets to zero the coefficients that are in the full model but not the reduced one. (a) is the overall F test.

### mc B ★
The overall F test has p < 0.001, but all four t tests have p > 0.2. What is the most likely explanation?
- a) The F test was computed incorrectly.
- b) The predictors are collinear, so each adds little once the others are in the model.
- c) None of the predictors is related to y.
- d) The errors are not Normal.
why: Each t test asks what one predictor adds given all the others. Predictors that share information all look dispensable one at a time.

### mc A
Adding a third predictor moves $R^2$ from 0.610 to 0.613 and adjusted $R^2$ from 0.602 to 0.601. Best conclusion?
- a) The new predictor probably isn't worth including.
- b) The new predictor is useful, because $R^2$ went up.
- c) The calculation is wrong, because both must move in the same direction.
- d) The new predictor is collinear with the others.
why: $R^2$ never falls when you add a predictor. Adjusted $R^2$ fell, so the improvement didn't pay for the extra predictor.

### mc D
Which pair of models can **not** be compared with an F test?
- a) y ~ x1 and y ~ x1 + x2
- b) y ~ x1 and y ~ x1 * x2
- c) y ~ x1 + x2 and y ~ x1 * x2
- d) y ~ x1 + x2 and y ~ x1 + x3
why: The F test needs nested models. In (d), neither model is the other with some $\beta$'s set to 0. Use adjusted $R^2$.

### mc B
n = 50. The full model has 4 predictors and the reduced model has 1. What are the df of the partial F statistic?
- a) 4 and 45
- b) 3 and 45
- c) 3 and 48
- d) 1 and 48
why: Numerator: the number of $\beta$'s set to 0, $4 - 1 = 3$. Denominator: the full model's residual df, $50 - 4 - 1 = 45$.

### num ★
Reduced model: RSS = 500 on 47 df. Full model: RSS = 420 on 45 df. Compute the partial F statistic and its df.
answer: $F = \frac{(500 - 420)/2}{420/45} = \frac{40}{9.33} \approx 4.29$ on 2 and 45 df (p ≈ 0.02, so reject at 5%).
why: Drop in RSS per added predictor, divided by the full model's RSS per df.

### mc A ★
A study with n = 2000 reports an overall F p-value below 0.001 and $R^2 = 0.04$. Which is correct?
- a) There is strong evidence of a linear association, but it explains little of the variation in y.
- b) The results contradict each other.
- c) The model predicts y accurately.
- d) The linearity assumption must be violated.
why: A small p-value means "probably not zero," not "large." With a big sample, weak relationships are easy to detect.

### mc C
An observation has a typical x but a very large y. If it's removed, what most likely happens?
- a) The slope changes a lot and $\hat\sigma$ barely changes.
- b) Both the slope and $\hat\sigma$ change a lot.
- c) The slope barely changes, $\hat\sigma$ falls, and the slope's p-value gets smaller.
- d) Nothing changes.
why: A y outlier inflates $\hat\sigma$. Removing it shrinks the SE, so t moves away from 0.

### mc D ★
A leverage point has an x far from the rest but lies almost exactly on the line through the other points. If it's removed, what happens?
- a) The slope changes a lot.
- b) $\hat\sigma$ falls a lot.
- c) The slope's standard error falls.
- d) The slope barely changes, but its standard error gets larger.
why: This point agrees with the trend, so it wasn't distorting the slope. It was adding spread in x, and $\text{se}(\hat\beta_1) = \sqrt{\hat\sigma^2/((n-1)S_x^2)}$ grows when $S_x^2$ shrinks.

### mc B
When is it justified to delete an outlier?
- a) When deleting it raises $R^2$.
- b) When the value is impossible or clearly a recording mistake.
- c) When deleting it makes the slope significant.
- d) When its residual is the largest in the data.
why: Otherwise, keep it and compare the fits with and without it.

### mc C
Two predictors each have a VIF of 12. Which statement is correct?
- a) The model can't be fit.
- b) The estimates are biased.
- c) The estimates are unbiased, but their standard errors are inflated.
- d) The overall F test is invalid.
why: Collinearity costs precision, not validity. Only **exact** collinearity stops the fit.

### mc A
The residuals fan out as the fitted values increase, with no curve. What can you still trust?
- a) The estimated coefficients, but not the p-values or CIs.
- b) The p-values and CIs, but not the coefficients.
- c) Both.
- d) Neither.
why: Non-constant variance breaks inference only. A **curve** would break everything.

### mc D
The residual plot is U-shaped and $R^2 = 0.93$. Best response?
- a) The fit is good, because $R^2$ is high.
- b) The fit is good if the overall F test is significant.
- c) The variance isn't constant, so transform y.
- d) The linear model has the wrong shape, so transform x and/or y and check again.
why: $R^2$ and F don't check shape. A U is a linearity problem, not a variance problem.

### mc C
Region has 4 levels. In y ~ age + region, how do you test whether region matters?
- a) Look at the region row with the smallest p-value.
- b) The overall F test.
- c) A partial F test of 3 coefficients.
- d) A partial F test of 4 coefficients.
why: 4 levels → 3 indicators, all set to 0 in $H_0$. The overall F would also test age.

### mc A ★
In score ~ hours * tutor, what does the t test on the `tutor` row test?
- a) Whether the groups differ at 0 hours
- b) Whether tutoring matters at all
- c) Whether the slopes differ between the groups
- d) Whether the groups differ at the average number of hours
why: With an interaction, $\beta_{tutor}$ is the difference in **intercepts**. (c) is the `hours:tutor` row; (b) needs a partial F test of both terms.

### mc B
A logistic model has null deviance 210 on 149 df and residual deviance 198 on 146 df. What is the test of all the slopes?
- a) $\chi^2 = 198$ on 146 df
- b) $\chi^2 = 12$ on 3 df
- c) $F = 12$ on 3 and 146 df
- d) $\chi^2 = 12$ on 146 df
why: Null − residual deviance $= 12$, with df $= 149 - 146 = 3$ = the number of predictors (p ≈ 0.007).

### mc D ★
Which result is **impossible**?
- a) Adding a predictor lowers adjusted $R^2$.
- b) Adding a predictor changes the sign of another slope.
- c) Two predictors are jointly significant but not individually.
- d) Adding a predictor to a logistic model raises its deviance.
why: The bigger model can always copy the smaller one, so the deviance (like RSS) can only fall or stay the same.

### mc C
Of 100 people with $\hat p \approx 0.30$, 52 had $Y = 1$. What does this show?
- a) The model is calibrated.
- b) The model's predictions are too high for this group.
- c) The model's predictions are too low for this group.
- d) The coefficients aren't significant.
why: 30% predicted vs 52% observed. That gap is too big to be randomness with 100 people.

### mc D ★
We test $H_a: \beta_1 < 0$. The output shows Estimate = 0.6 and Pr(>|t|) = 0.08. What is the one-sided p-value?
- a) 0.04
- b) 0.08
- c) 0.16
- d) 0.96
why: The estimate points **against** $H_a$, so the p-value is the large side: $1 - 0.08/2 = 0.96$.

### mc B
OLS residuals in time order come in long runs, and the partial autocorrelation is outside the dashed lines only at lag 1. What's the best next step?
- a) Report the OLS confidence interval.
- b) Fit GLS with AR(1) errors.
- c) Delete the observations in the longest run.
- d) Transform x.
why: The errors are correlated, so OLS inference isn't valid. A cutoff after lag 1 points to AR(1).
