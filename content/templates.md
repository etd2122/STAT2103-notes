Fill in the **[brackets]** with the context: the units (fish, storms, plants), the variable names, the numbers and their units. Every interpretation should mention **what** was measured, **on whom**, and **in what units**.

## Regression line

:::template Slope (observational data)
"For [units] whose [x] differs by 1 [x-unit], we predict their [y] to differ by [$\hat\beta_1$] [y-unit], on average."

*Example:* "For hurricanes whose central pressures differ by 1 mb, we predict their max wind speeds to differ by 0.91 knots on average, with the lower-pressure storm faster."

Never write "increasing x causes y to increase" for observational data. Use "differ by."
:::

:::template Slope (randomized experiment)
"Increasing [x] by 1 [x-unit] causes [y] to increase by [$\hat\beta_1$] [y-unit], on average."

Only when x was **randomly assigned** (e.g. nitrogen doses in HW 5).
:::

:::template Intercept
"For [units] with [x] = 0, the predicted average [y] is [$\hat\beta_0$] [y-unit]."

Then say whether that's meaningful: "This isn't meaningful, since [x = 0 is impossible / far outside the observed range of x]."
:::

:::template Predicted value
"For [units] with [x] = [value], the model predicts an average [y] of [$\hat y$] [y-unit]."

If the value is outside the observed range of x, add: "This is extrapolation and may not be reliable."
:::

:::template Residual
"[This unit]'s [y] was [|residual|] [y-unit] [above / below] what the model predicts for its [x]."

Residual = observed − predicted $= y_i - \hat y_i$; positive means above the line.
:::

## Intervals

:::template Confidence interval for a mean or proportion
"We are [95]% confident that the true [average / proportion of] [y] among [population] is between [L] and [U] [units]."

Never "95% probability," and never "95% of [individuals] fall in this range."
:::

:::template Confidence interval for the slope
"We are [95]% confident that [units] whose [x] differs by 1 [x-unit] differ in average [y] by between [L] and [U] [y-unit]."

If 0 is not in the interval, there's evidence of a linear relationship at the matching α.
:::

:::template Confidence interval for the mean response (at x*)
"We are [95]% confident that the true **average** [y] among all [units] with [x] = [x*] is between [L] and [U] [y-unit]."
:::

:::template Prediction interval (one new observation at x*)
"We are [95]% confident that [this specific / a new] [unit] with [x] = [x*] will have [y] between [L] and [U] [y-unit]."

Always wider than the CI at the same x*.
:::

:::template Comparing interval widths
- **Higher confidence level** → wider: "To be more confident, the interval has to cover a wider range."
- **PI vs CI** → PI wider: "It accounts for individual variation around the average, not just uncertainty in the average."
- **Far from $\bar x$** → wider: "We're least certain about the line far from the center of the data."
:::

## Hypothesis tests

:::template Hypotheses
"$H_0$: [parameter] = [value] ([no effect / no change / no linear relationship]). $H_A$: [parameter] [$\ne$ / $>$ / $<$] [value]."

Always about **population** parameters ($p$, $\mu$, $\beta_1$), never $\hat p$, $\bar x$ or $\hat\beta_1$. The direction comes from the research question.
:::

:::template p-value meaning
"If [$H_0$ in words] were true, there would be a [p × 100]% chance of seeing [a sample result / an estimated slope] at least as extreme as ours."

**Not** "the probability that $H_0$ is true."
:::

:::template Conclusion: reject H₀
"Since the p-value ([p]) is less than α = [0.05], we reject $H_0$. There is evidence that [$H_A$ in context, e.g. there is a positive linear association between nitrogen dose and plant biomass]."
:::

:::template Conclusion: fail to reject H₀
"Since the p-value ([p]) is greater than α = [0.05], we fail to reject $H_0$. There is not enough evidence that [$H_A$ in context]."

Never "accept $H_0$" or "prove there's no effect."
:::

## Model quality

:::template R²
"[R² × 100]% of the variation in [y] is explained by its linear relationship with [x]."

A low R² means a weak linear relationship **or** a non-linear one. Check the plot.
:::

:::template Correlation r
"There is a [strong / moderate / weak] [positive / negative] linear association between [x] and [y] (r = [value])."
:::

:::template Residual standard error σ̂
"The observed [y] values typically fall about [$\hat\sigma$] [y-unit] above or below the values predicted by the line."
:::

:::template Describing a scatter plot
"The association between [x] and [y] is [positive / negative], [roughly linear / curved], and [strong / moderate / weak], [with / without] unusual points [describe them]."

Always cover **direction, form, strength, unusual points**.
:::

:::template Diagnosing a residual plot
- **Curve / U-shape:** "The residuals show a systematic [U-shaped] pattern, so the linearity assumption appears violated. Estimates, inference and predictions are not reliable; try transforming x and/or y."
- **Fan shape:** "The spread of the residuals increases with x, so the constant-variance assumption appears violated. The estimates and predictions are still valid, but confidence intervals and hypothesis tests are not."
- **Random scatter:** "The residuals are scattered evenly around 0 with similar spread at all x, so there's no evidence of violated linearity or constant variance."
:::

## Transformed models

:::template log(y) model
"For [units] whose [x] differs by 1 [x-unit], we predict [y] to be [$e^{\hat\beta_1}$] times as large, on average (about [($e^{\hat\beta_1} - 1$) × 100]% [higher / lower])."
:::

:::template log–log model
"For [units] whose [x] is [k] times as large, we predict [y] to be [$k^{\hat\beta_1}$] times as large, on average. Roughly, a 1% difference in [x] goes with a [$\hat\beta_1$]% difference in [y]."
:::

## Categorical predictors and interactions

:::template Indicator (binary) coefficient
"On average, [group with x = 1] have [y] that is [$|\hat\beta|$] [units] [higher / lower] than [group with x = 0][, among units with the same [other predictors]]."
:::

:::template Coefficient of a k-level categorical predictor
"On average, [level j] [units] have [y] [$|\hat\beta_j|$] [higher / lower] than [baseline level] [units][, holding [other predictors] constant]."

The intercept is the expected y for the **baseline** level (with all other predictors at 0).
:::

:::template Interaction term (binary × quantitative)
"The slope for [x₁] is [$\hat\beta_1$] for [group 0] and [$\hat\beta_1 + \hat\beta_3$] for [group 1]: a 1-[unit] difference in [x₁] is associated with a [$|\hat\beta_3|$] [smaller / larger] average difference in [y] for [group 1] than for [group 0]."
:::

:::template Conclusion: significant interaction
"Since the p-value for the interaction term ([p]) is less than α = [0.05], we reject $H_0: \beta_3 = 0$. There is evidence that the relationship between [x₁] and [y] differs depending on [x₂]."
:::

:::template Interaction between two quantitative predictors
"Among [units] with the same [x₂], a 1-[unit] difference in [x₁] is associated with an average difference of [$\hat\beta_1$] + [$\hat\beta_3$] × [x₂] in [y]."
:::

## Logistic regression

:::template Odds multiplier, one predictor (professor's wording, L19 p. 12) ★
"For [units] whose [x] differ by 1 [unit], we expect their odds of [Y = 1 outcome] to differ by a multiplicative factor of $\exp(\hat\beta_1)$ ≈ [value], approximately a [$|e^{\hat\beta_1} - 1| \times 100$]% difference." Say **higher** odds if $e^{\hat\beta_1} > 1$, **lower** if $e^{\hat\beta_1} < 1$.
:::

:::template Odds multiplier, one predictor (equivalent)
"A 1-[unit] difference in [x] is associated with odds of [Y = 1 outcome] that are [$e^{\hat\beta_1}$] times as large, on average: about [$|e^{\hat\beta_1} - 1| \times 100$]% [higher / lower] odds."
:::

:::template $\hat\beta_1$ on the log odds scale (L19 p. 11)
"$\hat\beta_1$ = [value] is the expected difference in log odds of [Y = 1 outcome] for a one-unit difference in [x]."
:::

:::template Negative coefficient
"For [units] whose [x] differ by 1 [unit], we expect their odds of [Y = 1 outcome] to differ by a factor of $e^{\hat\beta_1}$ ≈ [value < 1]: about [$(1 - e^{\hat\beta_1}) \times 100$]% **lower** odds."
:::

:::template Intercept (L19 p. 10, 13)
"If [all x] = 0, we predict a [$\frac{e^{\hat\beta_0}}{1 + e^{\hat\beta_0}} \times 100$]% probability of [Y = 1 outcome]." Note if $x = 0$ is outside the data (extrapolation).
:::

:::template Predicted probability from R
"`predict(model, newdata, type = "response")` = [value]: we estimate that [a unit] with [x] = [value] has roughly a [value × 100]% probability of [Y = 1 outcome]." (Without `type = "response"` the number is the log odds.)
:::

:::template One coefficient's z test (summary row)
"For [x_k], z = [z] and the two-sided p-value is [p]. Since [p] [< / >] α = [0.05], we [reject / fail to reject] $H_0: \beta_k = 0$: [x_k] [is / is not] a significant predictor of [Y = 1 outcome] in a model that already includes [other predictors]."
:::

:::template Odds multiplier, multiple predictors
"Among [units] with the same [other predictors], a 1-[unit] difference in [x_k] is associated with [$|e^{\hat\beta_k} - 1| \times 100$]% [higher / lower] odds of [Y = 1 outcome]."
:::

:::template Probability threshold
"For [x] of [value] and above, we predict at least a [p*] probability of [Y = 1 outcome]." (Solve $\log\frac{p^*}{1-p^*} = \hat\beta_0 + \hat\beta_1 x$.)
:::

:::template Doubling the odds
"[Units] with [$\log(2)/\hat\beta_1$] more [x] have predicted odds of [Y = 1 outcome] twice as high."
:::

:::template Chi-squared test vs the null model
"The deviance drops from [null deviance] to [model deviance], a difference of [D] on [p] df (p-value [p]). Since [p] < α = [0.05], we reject $H_0: \beta_1 = \dots = \beta_p = 0$: [predictors] are useful for predicting [Y = 1 outcome]."
:::

:::template Chi-squared test for nested models
"Adding [extra predictors] lowers the deviance by [D] on [df] df (p-value [p]). Since [p] < α = [0.05], we reject $H_0$: [extra predictor 1], [extra predictor 2], or both significantly improve our ability to predict [Y = 1 outcome], in a model that also accounts for [predictors in the reduced model]."
:::

:::template Calibration
"For [units] with [x] = [value], the model predicts a [$\hat p$] probability of [Y = 1 outcome], and [observed %] of those in the data had it: [close, so the model looks calibrated here / far apart, so the model is not calibrated]."
:::

## Time series and autoregressive models

:::template AR(1) slope
"A [1 unit] higher [y] at time t − 1 is associated with a [$\hat\beta_1$] higher predicted [y] at time t." (Eggs: a \$1 higher price last week → \$0.91 higher predicted price this week.)
:::

:::template Choosing the lags from the correlograms
"The autocorrelations trail off, and the partial autocorrelations are outside the dashed lines through lag [p] and inside them after, so an AR([p]) model looks appropriate."
:::

:::template Checking independence of the errors
"Plotted in order, the residuals [bounce around 0 with no pattern / come in runs of all-positive and all-negative values], and the plot of $\hat e_i$ vs $\hat e_{i+1}$ is a [symmetric blob / diagonal shape], so the errors look [independent / positively correlated]. [If correlated: the slope estimates are still unbiased, but the usual CIs and tests aren't valid.]"
:::

:::template Forecast
"With [y] = [value] at the last time point, we forecast [$\hat\beta_0 + \hat\beta_1 \times$ value] for the next one. Plugging that in gives [value 2] for the step after, which is less certain because it treats the first forecast as if it were known."
:::

## Regression with correlated errors (GLS)

:::template Estimated autocorrelation of the errors (Phi)
"The estimated lag 1 autocorrelation of the error terms is $\hat\rho$ = [Phi] (row `Phi` in the gls output): errors one time step apart are [strongly / weakly] [positively / negatively] correlated." (Example 1: Phi = 0.919, strong positive correlation.)
:::

:::template GLS confidence interval for the slope
"Allowing for AR(1) errors, we are 95% confident that a [1 unit] increase in [x] is associated with an increase of between [lower] and [upper] in the average [y]. The interval [does not include / includes] 0, so [there is / there isn't] strong evidence of a linear relationship." (Example 1: between 1.619 and 1.720.)
:::

:::template Diagnosing AR(1) residuals before fitting GLS
"The OLS residuals plotted in order come in runs above and below 0, the plot of $\hat e_i$ vs $\hat e_{i+1}$ is a rising diagonal, and the partial autocorrelations are outside the dashed lines only at lag 1. Since the rows are in the order the data were collected, an AR(1) structure for the errors is appropriate, so we fit a GLS model with corAR1."
:::

:::template Forecast with AR(1) errors
"For the next time point with [x] = [value], we forecast $\hat\beta_0 + \hat\beta_1 \times$ [value] $+ \hat\rho \times$ [last residual] = [answer]. The last term adds [$\hat\rho \hat e_T$] because the final observation was [above / below] the line and the errors are correlated."
:::

## Mixed effects models

:::template Why grouped data violates independence
"Students at the same [school] tend to have [higher / lower] [y] than [x] alone predicts, so their residuals are mostly [positive / negative] together. The error terms are correlated within [school], which violates the independence assumption of the linear model."
:::

:::template Interpreting the school offset
"$\alpha_j$ is how much higher (or lower, if negative) the average [y] at school $j$ is than the average line $\beta_0 + \beta_1 x$, for students with the same [x]. The offsets average to 0 across schools."
:::

:::template Fixed or random effect?
"[Variable] should be a [fixed / random] effect because the data contain [all possible levels / only a random sample of the possible levels], and we are interested in [the coefficient for each level / how much the levels vary, not each level's value]."
:::

:::template Random slope interpretation
"At school $j$, a [1 unit] increase in [x] is associated with a $\beta_1 + c_j$ change in average [y]. Since the $c_j$ average to 0, the average slope across schools is $\beta_1$, but the association can differ from school to school."
:::

## Probability

:::template Expected value and SD of a random variable
"On average, [X] is [E(X)] [units], and it typically varies from that by about [SD] [units]."
:::

:::template z-score
"[Value] is [z] standard deviations [above / below] the mean."
:::
