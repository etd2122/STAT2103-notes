## Practice exams · PE1, 1B, 1C

### tf T
In a simple linear regression model, the expected value of Y when X = x* is $\beta_0 + \beta_1 x^*$. *(PE1 #1)*
why: The population line is the average of Y at each x. Individual Y values scatter around it, but the errors average to 0.

### tf F
The correlation between two variables depends on which variable is labeled X and which is labeled Y. *(PE1 #2)*
why: $r_{xy} = r_{yx}$; the formula is symmetric. The regression **slope** is what changes when you swap roles.

### tf T
If the data are a random sample from a population where the SLR model is true, $\hat\beta_1$ is unbiased: no systematic tendency to be too high or too low. *(PE1 #3)*
why: That's the definition of unbiased: $E(\hat\beta_1) = \beta_1$. Any one sample is off, but on average it's right.

### tf F
If a test fails to reject $H_0: \beta_1 = 0$, you can conclude there is no relationship between X and Y. *(PE1 #4)*
why: Fail to reject ≠ accept (the sample may be too small), and $\beta_1 = 0$ only rules out a **linear** relationship. A strong curve is still possible.

### tf T
For any fitted SLR, $\sum (y_i - \hat y_i)^2 \le \sum (y_i - \bar y)^2$. *(PE1 #5)*
why: The flat line $\hat y = \bar y$ is one possible line, and its SSE is SST. Least squares picks the best line, so SSE ≤ SST and $0 \le R^2 \le 1$.

### tf F
To check $E(\varepsilon) = 0$, compute the mean of the residuals; if it isn't close to 0, the assumptions are violated. *(PE1 #6)*
why: Least squares residuals **always** average exactly 0 (with an intercept), so this check can never detect anything. Look for **patterns** in residual plots instead.

### tf F
A 95% CI for mean sleep is 6.8 to 7.3 hours, so there's a 95% probability the true mean is between 6.8 and 7.3. *(PE1 #7)*
why: μ is fixed: it's in the interval or it isn't. "95%" describes the procedure. Say "95% confident," never "95% probability."

### tf F
One advantage of linear regression is reliable predictions for Y at X values beyond the observed range. *(PE1 #8)*
why: That's extrapolation. There's no evidence the straight-line pattern continues outside the data.

### tf F
When estimating a proportion p, CI widths use the t distribution to account for not knowing the true SD. *(PE1 #9)*
why: Proportion CIs use **z**: $\hat p \pm z\sqrt{\hat p(1-\hat p)/n}$. t is for means when σ is estimated by s (and for regression coefficients).

### tf F
The CLT guarantees that in sufficiently large random samples, the sample **values** approximately follow a normal distribution. *(PE1 #10)*
why: The CLT is about the **sample mean** $\bar X$. The individual data keep their own shape, however many you collect.

### tf F
If X and Y are independent, then $\text{var}(X - Y) = \text{var}(X) - \text{var}(Y)$. *(1B #1)*
why: Variances **add** even for a difference: $\text{var}(X - Y) = \text{var}(X) + \text{var}(Y)$. Subtracting doesn't cancel randomness.

### tf T
For any simple linear regression fit by least squares, the fitted line passes through $(\bar x, \bar y)$. *(1B #2)*
why: $\hat\beta_0 = \bar y - \hat\beta_1\bar x$, so plugging in $\bar x$ gives $\bar y$.

### tf F
Using the same sample, a 99% CI for μ will be narrower than a 95% CI for μ. *(1B #3)*
why: More confidence needs a bigger multiplier (2.58 vs. 1.96), so the 99% interval is **wider**.

### tf F
If a simple linear regression of Y on X has $R^2 = 0$, then X and Y are unrelated. *(1B #4)*
why: $R^2 = 0$ only means no **linear** relationship. A strong curved relationship can still exist.

### tf T
Holding n and σ fixed, collecting data whose x values are more spread out decreases the standard error of $\hat\beta_1$. *(1B #5)*
why: $\text{se}(\hat\beta_1) = \hat\sigma/\sqrt{(n-1)s_x^2}$: a bigger spread in x means a bigger denominator and a smaller SE.

### tf T
The CLT says that for a large enough random sample, the sampling distribution of $\bar X$ is approximately normal, even if the population itself is skewed. *(1B #6)*
why: That's exactly the CLT. Notice it's about $\bar X$, not the data.

### tf F
If the residual plot shows a fan shape (spread increasing with x), then $\hat\beta_0$ and $\hat\beta_1$ are biased. *(1B #7)*
why: Non-constant variance leaves the estimates **unbiased** and predictions fine. It breaks **inference**: CIs, tests and PIs. Only a linearity violation breaks the estimates.

### tf F
As the sample size grows very large, the width of a 95% prediction interval for an individual Y at $X = x^*$ shrinks toward zero. *(1B #8)*
why: The PI has $\hat\sigma\sqrt{1 + \tfrac1n + \cdots}$. The "1" (individual scatter) never goes away, so the width approaches $\pm 1.96\sigma$. Only the CI shrinks to 0.

### tf T
If a two-sided test of $H_0: \beta_1 = 0$ rejects at α = 0.05, then the 95% CI for $\beta_1$ does not contain 0. *(1B #9)*
why: Two-sided tests and CIs at matching levels always agree: the CI contains exactly the values the test would **not** reject.

### tf F
Two regressions are fit to samples of the same size. The one with the smaller p-value for the slope must have the larger estimated slope. *(1B #10)*
why: The p-value depends on $t = \hat\beta_1/\text{se}(\hat\beta_1)$. A small slope with a tiny SE can have a smaller p-value than a large, noisy slope.

### tf T
If $\text{cor}(X, Y) = -1$ and both variables have positive variance, then $\text{var}(X + Y) < \text{var}(X) + \text{var}(Y)$. *(1C #1)*
why: $\text{var}(X+Y) = \sigma_X^2 + \sigma_Y^2 + 2\rho\sigma_X\sigma_Y$, and ρ = −1 makes the last term negative. The two partly cancel.

### tf F
If 10 is added to every x value, both the estimated slope and the estimated intercept change. *(1C #2)*
why: Shifting x leaves the deviations $x - \bar x$ unchanged, so the **slope stays the same**. Only the intercept changes, since $\bar x$ moved.

### tf F
In simple linear regression, a 95% CI for the mean response has the same width at every $x^*$. *(1C #3)*
why: The $(x^* - \bar x)^2$ term makes it narrowest at $\bar x$ and wider farther away.

### tf T
If $X \sim N(\mu, \sigma^2)$, then $P(X \le \mu + 1.64\sigma) \approx 0.95$. *(1C #4)*
why: Standardize: $P(Z \le 1.64) = 0.95$, the 0.95 column of the table. $\mu + z\sigma$ is the percentile formula.

### tf F
The residual standard error $\hat\sigma$ is computed by dividing SSE by $n - 1$ and taking the square root. *(1C #5)*
why: Divide by $n - 2$, because two parameters ($\beta_0$, $\beta_1$) were estimated: $\hat\sigma = \sqrt{\text{SSE}/(n-2)}$.

### tf T
If a 90% CI for $\beta_1$ is (0.2, 1.8), then a two-sided test of $H_0: \beta_1 = 0$ rejects at α = 0.10. *(1C #6)*
why: A 90% CI matches a two-sided test at α = 0.10. 0 is outside the interval, so reject.

### tf T
Removing an outlier with an unusual y value but a typical x value will usually change $\hat\sigma$ much more than $\hat\beta_1$. *(1C #7)*
why: A point near the middle of the x range barely tilts the line, but its huge squared residual dominates SSE, and so $\hat\sigma$.

### tf F
With σ known, doubling the sample size cuts the width of a 95% CI for μ in half. *(1C #8)*
why: Width ∝ $1/\sqrt n$. Doubling n divides it by $\sqrt 2 \approx 1.41$. You need **4×** the data to halve it.

### tf F
A test that rejects $H_0$ at α = 0.05 will also reject $H_0$ at α = 0.01. *(1C #9)*
why: It's the reverse. p = 0.03 rejects at 0.05 but not at the stricter 0.01. Rejecting at 0.01 implies rejecting at 0.05.

### tf F
In a simple linear regression with r = 0.6, 60% of the variation in y is explained by its linear relationship with x. *(1C #10)*
why: $R^2 = r^2 = 0.36$, so 36%.

## Exam 1 (the real exam)

### tf F
A correlation of zero between two variables X and Y suggests there is no relationship between X and Y. *(Exam 1 #1)*
why: r only measures **linear** association; a U-shape can have r = 0.

### tf T
If X and Y are positively correlated, then var(X + Y) > var(X) + var(Y). *(Exam 1 #2)*
why: $\text{var}(X+Y) = \text{var}(X) + \text{var}(Y) + 2\,\text{cov}(X,Y)$, and cov > 0.

### tf F
If 90% of New Yorkers wear seat belts, P(8 of 10 sampled drivers do) $= 0.9^8 \cdot 0.1^2$. *(Exam 1 #3)*
why: Missing the $\binom{10}{8} = 45$ orderings: the answer is $45 \times 0.9^8 \times 0.1^2 \approx 0.19$.

### tf T
When testing a population mean, if $H_0$ is true, the p-value may take any value from 0 to 1. *(Exam 1 #4)*
why: It depends on the random sample. Under $H_0$ it's equally likely to land anywhere in [0, 1], which is why P(p < 0.05) = 0.05.

### tf T
For a CI for μ, a lower confidence level gives a narrower interval, all else equal. *(Exam 1 #5)*
why: Lower confidence → smaller critical value → smaller margin of error.

### tf F
In SLR, the residual for observation i is $y_i - (\beta_0 + \beta_1 x_i)$. *(Exam 1 #6)*
why: That's the **error**. The residual uses the fitted line: $y_i - (\hat\beta_0 + \hat\beta_1 x_i)$.

### tf T
A positive linear association between X and Y in observational data doesn't necessarily mean increasing X will increase Y. *(Exam 1 #7)*
why: Association ≠ causation; confounders can drive both.

### tf F
It's always true that $\sum (y_i - (\hat\beta_0 + \hat\beta_1 x_i))^2 \ge \sum (y_i - (\beta_0 + \beta_1 x_i))^2$. *(Exam 1 #8)*
why: Backwards: least squares minimizes the sum for this sample, so the fitted line's sum is **≤** the true line's.

### tf F
To check the Normality assumption in SLR, use a histogram of the response Y. *(Exam 1 #9)*
why: The assumption is about the errors: use a histogram or Q-Q plot of the **residuals**.

### tf T
The least squares line's prediction at $X = \bar x$ equals $\bar y$. *(Exam 1 #10)*
why: The fitted line always passes through $(\bar x, \bar y)$, since $\hat\beta_0 = \bar y - \hat\beta_1 \bar x$.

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

## Practice exam 2 · PE2

### tf F
In $\hat y = \hat\beta_0 + \hat\beta_1 x_1 + \hat\beta_2 x_2$, each estimated coefficient has the same value as in a simple regression using only that predictor. *(PE2 #1)*
why: In multiple regression each slope holds the other predictor constant, so the estimates generally change.

### tf F
One test of $H_0: \beta_1 = \beta_2 = \beta_3 = 0$ is mathematically equivalent to three separate tests of $H_0: \beta_k = 0$. *(PE2 #2)*
why: Three 5% tests have more than a 5% chance of at least one false rejection. The overall F test keeps it at 5%.

### tf T
The sum of squared residuals always decreases (or stays the same) when a predictor is added, even a useless one. *(PE2 #3)*
why: The bigger model can copy the smaller one by setting the new slope to 0, so least squares never does worse.

### tf T
With more than two predictors, VIFs can reveal multicollinearity that pairwise relationships don't show. *(PE2 #4)*
why: If $x_3 \approx x_1 + x_2$, each pair can look only moderately correlated. VIF uses all the other predictors together.

### tf F
Adjusted $R^2$ accounts for the additional uncertainty caused by correlation between predictors. *(PE2 #5)*
why: It accounts for the **number** of predictors. Correlation between predictors is what the VIF measures.

### tf T
Without an interaction between quantitative $X_1$ and categorical $X_2$, the regression lines for each category must be parallel. *(PE2 #6)*
why: Only the intercepts can differ. An interaction lets the slopes differ too.

### tf T
If a logistic regression fits well, the observed frequency of success among subjects with similar X should be close to the predicted probabilities. *(PE2 #7)*
why: That's calibration.

### tf T
The partial autocorrelation is more useful than the autocorrelation for choosing the order of an autoregressive model. *(PE2 #8)*
why: For an AR(p) model the partial autocorrelations cut off after lag p. The regular ones just trail off.

### tf F
Correlated errors only arise in time series data. *(PE2 #9)*
why: Grouped data has them too: students at the same school, or repeated measurements on one subject.

### tf F ★
With correlated errors, generalized least squares gives the same estimated slope and intercept as OLS, but with valid CIs and tests. *(PE2 #10)*
why: The CIs and tests part is right, but GLS minimizes a different expression, so the estimates differ somewhat.

### mc B
Point A has a typical x and a very large y. Point B has an x far from all the other data and sits below the trend. Removing which point would likely change the slope more? *(PE2 #11)*
- a) point A
- b) point B
- c) not enough information
why: B is a leverage point, far from $\bar x$. A is a y outlier, which mainly inflates $\hat\sigma$.

### mc C
The sample correlation between $X_1$ and $X_2$ is 0.9. The least squares estimators $\hat\beta_1$ and $\hat\beta_2$… *(PE2 #12)*
- a) cannot be calculated
- b) are not valid
- c) have high variance
why: They can't be calculated only when the collinearity is exact. Here they're still unbiased, just imprecise.

### mc D ★
$\log(\hat y) = \hat\beta_0 + \hat\beta_1 \log(x)$. Which is accurate? *(PE2 #13)*
- a) x differs by 3 → $\hat y$ differs by $3\hat\beta_1$
- b) x differs by 3 → $\hat y$ differs by a factor of $e^{\hat\beta_1}$
- c) x differs by a factor of 3 → $\hat y$ differs by a factor of $e^{3\hat\beta_1}$
- d) x differs by a factor of 3 → $\hat y$ differs by a factor of $3^{\hat\beta_1}$
why: $\log\hat y_2 - \log\hat y_1 = \hat\beta_1 \log 3$, and exponentiating gives $3^{\hat\beta_1}$.

### mc C
$\hat y = -1.84 + 0.53x_1 + 1.79x_2 - 0.003x_1x_2$, where $x_2 = 1$ for mothers with prenatal care. What is the equation for mothers **with** prenatal care? *(PE2 #14)*
- a) $\hat y = -1.84 + 0.53x_1$
- b) $\hat y = -0.05 + 1.79x_1$
- c) $\hat y = -0.05 + 0.527x_1$
- d) $\hat y = 1.79 + 0.53x_1$
why: Set $x_2 = 1$: the intercept is $-1.84 + 1.79$ and the slope is $0.53 - 0.003$.

### mc A
Which tool(s) could compare the model $\hat y = \hat\beta_0 + \hat\beta_1x_1 + \hat\beta_2x_2 + \hat\beta_3x_1x_2$ with one that uses only $x_1$? *(PE2 #15)*
- a) F test or adjusted $R^2$
- b) F test only
- c) adjusted $R^2$ only
- d) neither
why: The models are nested, so the F test of $H_0: \beta_2 = \beta_3 = 0$ works, and adjusted $R^2$ handles different numbers of predictors.

### num ★
Logistic regression of collision on years of experience: $\hat\beta_0 = -0.40$, $\hat\beta_1 = -0.08$. Interpret both numbers. *(PE2 FR 4)*
answer: A driver with no experience has an estimated $\frac{e^{-0.4}}{1 + e^{-0.4}} \approx 40.1\%$ probability of a collision. For a one-year difference in experience, the more experienced driver has $e^{-0.08} \approx 0.92$ times the **odds**, about 8% lower odds.
why: Intercept → probability at $x = 0$. Slope → multiplicative factor on the odds, not the probability.

### num ★
In the same model ($\hat\beta_0 = -0.40$, $\hat\beta_1 = -0.08$), at what experience is the predicted probability 50%, and what does that mean? *(PE2 FR 4d)*
answer: $0 = -0.40 - 0.08x$ → $x = -5$. Negative experience is impossible, so the estimated probability is below 50% for all drivers.
why: Probability 0.5 means log odds of 0.

### num
Efficiency (mpg) $= 30.2 - 7.7\,\text{SUV} - 13.1\,\text{truck} + 0.32\,\text{Age}$. Estimate the average for ten-year-old sedans, and the SUV vs truck difference at the same age. *(PE2 FR 5a–b)*
answer: Sedans: $30.2 + 0.32(10) = 33.4$ mpg. SUVs average $-7.7 - (-13.1) = 5.4$ mpg more than trucks of the same age.
why: Sedan is the baseline (both indicators 0). Two non-baseline groups differ by the difference of their coefficients.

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
