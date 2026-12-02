---
id: HW9
num: 9
title: Logistic regression and autoregressive models
pdf: assignments/hw9.pdf
lectures: L19, L20, L21
data: launch.csv, survey.csv, passengers.csv
topics: logistic regression, glm, family binomial, binary response, O-ring failure, Challenger, temperature, one-sided test, z test, two-sided p-value, histograms by group, interpreting coefficients, log odds, odds multiplier, probability 0.5, extrapolation, top-coded income, predicted vs observed, calibration, predict type response, multiple logistic regression, indicator predictor, nested models, chi-squared test, deviance, anova test Chisq, time series plot, lag plot, lagged scatter plot, autoregressive model, AR(1), lagged column, prediction, forecast next week
summary: Logistic regression on two data sets, then an AR(1) model. **Problem 1:** O-ring failures vs launch temperature (24 launches); the question is **one-directional** ("higher at **lower** temperature"), but R's p-value is two-sided. **Problem 2:** whether someone attended graduate school, from teenage family income, then income + intelligence score + self-esteem: histograms by group, the income where $\hat p = 0.5$, predicted vs observed at income 0, interpreting every coefficient, comparing two predictions, and a $\chi^2$ test for nested models. **Problem 3:** weekly airport passengers: time plot, lag plot, fit AR(1), predict from last week's count and forecast week 35. This guide gives concept checks and starter code, **not answers**. Data notes: in launch.csv the temperature column is called **`temp`**, not `temperature`; survey.csv has **2,584** rows and income is **capped at 75.001** (31 people); passengers.csv has **34** rows, so the AR(1) fit uses **33**.
---

## Problem 1 · O-ring failures and launch temperature

### box: Problem 1 · Is failure more likely when it's colder?
key: true
question: launch.csv has 24 space shuttle launches before Challenger (1986): failure (1 = O-ring failure) and outdoor temperature at launch (°F). Do the data suggest the probability of O-ring failure is higher on days with lower temperature? Fit an appropriate model and explain your conclusion.
code:
```r
launch <- read.csv("launch.csv")
names(launch)                   # the column is "temp", not "temperature"
nrow(launch); table(launch$failure)
fit1 <- glm(failure ~ temp, family = "binomial", data = launch)
summary(fit1)$coefficients
```
explain:
- **Concept check: which model?** The response is 0/1, so **logistic regression** (L19), not `lm`. Model: $\log\frac{p}{1-p} = \beta_0 + \beta_1\,\text{temp}$ with $p = P(\text{failure} = 1 \mid \text{temp})$.
- **Concept check: the hypotheses.** "Higher probability at **lower** temperature" means probability goes **down** as temp goes up: $H_0: \beta_1 = 0$ vs $H_A: \beta_1 < 0$. That's **one-sided**.
- **Concept check: one- vs two-sided.** `Pr(>|z|)` in the `temp` row is **two-sided**. If $\hat\beta_1$ has the sign $H_A$ predicts (negative), the one-sided p-value is **half** of it. If the sign were the other way, halving would be wrong. Say which p-value you used.
- **Explain the conclusion** in context, with the direction (sign of $\hat\beta_1$) and, if you want, the odds version: each 1°F warmer multiplies the odds of failure by $e^{\hat\beta_1}$ (Templates page, "Odds multiplier").
idea: The sign of $\beta_1$ is the direction of the relationship; the z test on that row is the evidence. Logistic regression only allows a probability that always rises or always falls with temp (L20), and that's the question being asked.
walk:
- Fit → read the `temp` row: sign, z value, p → decide one- vs two-sided → compare to α = 0.05 → one or two sentences in context.
- Optional: `plot(launch$temp, launch$failure)` to see where the 1s are.
pitfall:
- Using `lm()` on a 0/1 response.
- Writing `failure ~ temperature`. R stops with "object 'temperature' not found".
- Reporting the two-sided p-value for a one-sided question without saying so.
- Overclaiming: 24 launches is a small sample, and none were below 53°F (Challenger launched at about 31°F). That's extrapolation. Fair to mention, not required.

## Problem 2 · Graduate school, family income, intelligence and self-esteem

### box: Problem 2(a) · Income histograms for grad = 1 vs grad = 0
question: Create two histograms: family incomes of respondents who attended graduate school, and of those who didn't. Comment briefly on any differences.
code:
```r
survey <- read.csv("survey.csv")
nrow(survey); table(survey$grad)
par(mfrow = c(1, 2))
hist(survey$income[survey$grad == 1], main = "Attended grad school",
     xlab = "Family income in 1978 ($1000s)", xlim = c(0, 80))
hist(survey$income[survey$grad == 0], main = "Did not attend",
     xlab = "Family income in 1978 ($1000s)", xlim = c(0, 80))
par(mfrow = c(1, 1))
```
explain:
- **Concept check:** this is the L20 way to check the logistic shape: look at $x$ **separately** for $Y = 1$ and $Y = 0$.
- **Comment on:** center (where most incomes are), spread, shape (skew), and anything odd. Compare the two, don't just describe each.
- Use the **same x-axis range** (`xlim`) on both, or the comparison is misleading. The groups are very different sizes, so compare shapes, not bar heights.
idea: If grad school is more likely at higher incomes, the grad = 1 histogram should sit further right.
walk:
- `table(survey$grad)` first so you know the group sizes.
- Look at the far right of both histograms: income is **capped at 75.001** (31 people sit exactly there), so the top bar is a pile-up, not a real bump.
pitfall:
- Comparing counts instead of shape. The grad = 0 group is much bigger.
- Treating the 75.001 spike as real data.

### box: Problem 2(b) · Fit grad ~ income
question: Fit a logistic regression with grad as the response and income as the predictor. Report the estimated coefficients.
code:
```r
fit_b <- glm(grad ~ income, family = "binomial", data = survey)
summary(fit_b)$coefficients
```
explain:
- **Report** the fitted equation on the **log odds** scale: $\log\frac{\hat p}{1-\hat p} = \hat\beta_0 + \hat\beta_1\,\text{income}$, with your numbers.
- Income is in **\$1000s**, so $\hat\beta_1$ is per \$1,000.
idea: Same model as L20's `highesteem ~ reading`, with different variables.
walk:
- Copy both Estimates with enough decimals. You need them for (c), (d) and (f).
pitfall:
- Writing $\hat p = \hat\beta_0 + \hat\beta_1 x$. The linear part is the **log odds**, not the probability.

### box: Problem 2(c) · The income where p̂ = 0.5
key: true
question: In the model from (b), at what family income is the estimated probability of attending grad school equal to 0.5? How does that compare to the observed incomes in the data?
code:
```r
b <- coef(fit_b)
# solve log(0.5/(1-0.5)) = b[1] + b[2]*income for income
range(survey$income)
sum(survey$income == 75.001)
```
explain:
- **Concept check:** $p = 0.5 \Rightarrow \frac{p}{1-p} = 1 \Rightarrow \log(1) = 0$. So solve $0 = \hat\beta_0 + \hat\beta_1 x$, i.e. $x = -\hat\beta_0/\hat\beta_1$ (L19, Templates page "Probability threshold").
- **Compare** your $x$ with `range(survey$income)`. Is it inside the data, near the edge, or beyond it? If it's beyond, the 0.5 point is **extrapolation**: no one in the data actually has that income.
- Remember the cap: an income recorded as 75.001 means "75 or more," so the data can't tell you what happens above it.
idea: The 0.5 point is where the logistic curve crosses the middle. With a weak predictor it can sit far from the data.
walk:
- Do the algebra by hand, then check with `predict(fit_b, data.frame(income = YOUR_X), type = "response")`: it should print 0.5.
pitfall:
- Plugging $p = 0.5$ straight into the linear equation instead of $\log(0.5/0.5) = 0$.
- Giving the number without the comparison the question asks for.

### box: Problem 2(d) · Income = 0: predicted vs observed
key: true
question: What is the predicted probability of grad school for family income 0? Among respondents with income 0, what fraction attended? Compare, and comment on what this says about the model fit.
code:
```r
predict(fit_b, data.frame(income = 0), type = "response")
sum(survey$income == 0)                  # how many people is this?
mean(survey$grad[survey$income == 0])    # observed fraction
```
explain:
- **Concept check:** at income 0 the log odds is just $\hat\beta_0$, so $\hat p = \frac{e^{\hat\beta_0}}{1 + e^{\hat\beta_0}}$. You need `type = "response"`; without it R gives the log odds (L20).
- This is a **calibration** check (L20): a calibrated model's $\hat p$ should be close to the observed fraction of 1s.
- **Comment with the sample size in mind:** count how many people have income 0. With only a handful, the observed fraction jumps a lot from one person, so a gap could be randomness rather than a bad model. Say which explanation you think fits, and why.
idea: One $x$ value is one calibration bucket. Small buckets are noisy.
walk:
- Predicted → observed → their difference → is n large enough to judge? → one or two sentences on fit.
pitfall:
- Forgetting `type = "response"` and comparing log odds to a fraction.
- Calling the model badly calibrated from a handful of people without mentioning n.

### box: Problem 2(e) · Fit grad ~ income + intel + esteem, interpret each coefficient
key: true
question: Fit a new logistic regression with income, intel and esteem as predictors. Report the coefficients and interpret each one.
code:
```r
fit_e <- glm(grad ~ income + intel + esteem, family = "binomial", data = survey)
summary(fit_e)$coefficients
exp(coef(fit_e))      # odds multipliers
```
explain:
- **Intercept:** log odds of grad school for income 0, intel 0, esteem 0. Check `range(survey$intel)` to decide whether that person is realistic.
- **income, intel:** each is a multiplier on the **odds**: a 1-unit difference (\$1,000 of income, or 1 test point) multiplies the odds by $e^{\hat\beta_k}$, **holding the other two predictors fixed**. Turn it into "about ___% higher/lower odds" (Templates page, "Odds multiplier, multiple predictors").
- **esteem (0/1 indicator):** $e^{\hat\beta_3}$ = the odds for **very high self-esteem** divided by the odds for **not**, among people with the **same income and intel** (indicator idea from L17, odds idea from L19).
- Notice whether the income coefficient changed from (b). If it did, ask why: income is probably related to intel.
idea: Logistic coefficients add to the **log odds**, so they **multiply** the odds. Each one holds the others fixed, as in multiple regression.
walk:
- One sentence per coefficient, four sentences total. Use $e^{\hat\beta}$ for the slopes.
pitfall:
- "A 1-unit increase raises the probability by $\hat\beta$." That's wrong: $\hat\beta$ is on the log-odds scale, and the change in probability depends on where you start.
- Leaving out "holding the other predictors fixed."
- Using causal words ("raising income causes …"). These are survey data.

### box: Problem 2(f) · Predict for income 64, intel 50, esteem 0 from both models
question: Use the models from (b) and (e) to estimate the probability of grad school for (income = 64, intel = 50, esteem = 0). Compare the two predictions. Does the difference make sense in context?
code:
```r
person <- data.frame(income = 64, intel = 50, esteem = 0)
predict(fit_b, person, type = "response")
predict(fit_e, person, type = "response")
summary(survey$intel)
mean(survey$esteem)
```
explain:
- **Concept check:** model (b) only sees income, so it treats this person like everyone else with income 64. Model (e) **also** knows their intel and esteem.
- **To explain the difference,** place the person in the data: is 64 a high income here? Is intel = 50 high or low compared with `summary(survey$intel)`? How common is esteem = 0?
- Then the logic: a high-income person who scores in the middle on intel and doesn't report very high self-esteem. Should model (e) give a higher or lower probability than income alone suggests, and does yours?
idea: Adding predictors lets the model notice when someone's other traits don't fit the usual pattern for their income.
walk:
- Two `predict` calls with `type = "response"` → compare → locate the person in each variable's distribution → explain in two or three sentences.
pitfall:
- Forgetting `type = "response"` in one of the two calls, so you compare a log odds to a probability.
- Saying the bigger model is "right" just because it's bigger. Explain using the data.

### box: Problem 2(g) · Chi-squared test: model (b) vs model (e)
key: true
question: Compare the model from (b) to the model from (e) using an appropriate hypothesis test. State the hypotheses mathematically and explain what the conclusion means in context.
code:
```r
anova(fit_b, fit_e, test = "Chisq")
```
explain:
- **Concept check: which test?** The models are **nested**: (e) = (b) + intel + esteem. In logistic regression the test is the **deviance difference compared to $\chi^2$** (L20), not an F test.
- **Hypotheses:** $H_0: \beta_{\text{intel}} = \beta_{\text{esteem}} = 0$ in the model with income, vs $H_A$: at least one of them $\ne 0$.
- **Read the output:** `Deviance` in row 2 = deviance(reduced) − deviance(full); `Df` = number of extra predictors (should be 2); `Pr(>Chi)` = p-value.
- **Conclusion in context** (Templates page, "Chi-squared test for nested models"): intel, esteem, or both improve our ability to predict grad school attendance **in a model that already accounts for family income**.
idea: Same logic as the partial F test (L15). Does adding these predictors reduce the deviance by more than chance would?
walk:
- Put the **smaller** model first in `anova()`. Check that Df = 2.
pitfall:
- Testing each coefficient separately with its z value. The question asks for one test comparing the two models.
- Forgetting `test = "Chisq"`: then `anova` prints deviances but no p-value.
- Concluding "both intel and esteem matter." Rejecting $H_0$ means **at least one** does.

## Problem 3 · Weekly airport passengers

### box: Problem 3(a) · Plot the trend over time
question: Make a plot showing the trend in the data over time, and comment briefly on what you see.
code:
```r
pass <- read.csv("passengers.csv")
y <- pass$passengers
n <- length(y)            # 34
plot(y, type = "l", xlab = "Week", ylab = "Passengers",
     main = "Weekly passengers")
```
explain:
- **Concept check:** a time series is plotted in **time order** with a line (`type = "l"`), as in the L21 egg-price plot.
- **Comment on:** overall direction, how jumpy it is week to week, and any **sudden change in level** (a step up or down that stays) as opposed to a gradual trend.
idea: The plot shows whether nearby weeks look alike, which is the reason to use an autoregressive model.
walk:
- Describe the first part, the last part, and anything that happens in between.
pitfall:
- Sorting the data or plotting points without lines. Order is the point.

### box: Problem 3(b) · Lag plot: y_t vs y_{t+1}
key: true
question: Make a scatter plot of the data against the same values lagged by 1, i.e. points $(y_t, y_{t+1})$. Comment briefly on what you see.
code:
```r
plot(y[1:(n-1)], y[2:n],
     xlab = "Passengers in week t", ylab = "Passengers in week t+1")
cor(y[1:(n-1)], y[2:n])    # lag 1 sample correlation
```
explain:
- **Concept check:** pairs $(y_1, y_2), (y_2, y_3), \dots, (y_{33}, y_{34})$: **33 points**, not 34 (L21).
- **What to look for (L21):** a **diagonal** band means weeks next to each other are correlated (lag 1 autocorrelation); a **symmetric blob** means they aren't.
- Write `1:(n-1)` with parentheses. `1:n-1` means `(1:n) - 1` and only works by accident (L21 tip).
- Look for clusters too. If (a) showed a step in the level, you may see two groups of points.
idea: If $y_{t+1}$ is predictable from $y_t$, a straight-line model of one on the other (AR(1)) is reasonable.
walk:
- Plot → shape → direction → strength (the `cor` value) → anything unusual.
pitfall:
- Plotting $y$ against week number again. That's (a).
- Mixing up the axes: x = week $t$, y = week $t+1$.

### box: Problem 3(c) · Fit AR(1)
question: Fit an autoregressive model of order 1 and report the estimated coefficients.
code:
```r
passdata <- data.frame(passengers      = y[2:n],
                       passengers_lag1 = y[1:(n-1)])
nrow(passdata)    # 33
ar1 <- lm(passengers ~ passengers_lag1, data = passdata)
summary(ar1)$coefficients
```
explain:
- **Model (L21):** $Y_t = \beta_0 + \beta_1 Y_{t-1} + \varepsilon_t$, fit with least squares on a lagged column, the same setup as the eggs example.
- **Report** $\widehat{\text{passengers}}_t = \hat\beta_0 + \hat\beta_1 \,\text{passengers}_{t-1}$ with your numbers.
- Optional: say what $\hat\beta_1$ means (each extra passenger last week goes with $\hat\beta_1$ more predicted passengers this week).
idea: "Autoregressive" means regressing $Y$ on its own earlier value.
walk:
- Build the two columns → `lm` → copy the Estimates.
pitfall:
- `lm(y ~ y)`, or forgetting to drop the first week (no previous value).
- Shifting the wrong way: row 1 should be (week 2, week 1), not (week 1, week 2).

### box: Problem 3(d) · Predict when last week had 33,000
question: Using the model from (c), what number of passengers would you predict for a week when the airport had 33,000 passengers the previous week?
code:
```r
predict(ar1, data.frame(passengers_lag1 = 33000))
```
explain:
- **Concept check:** plug $Y_{t-1} = 33{,}000$ into the fitted equation, like any regression prediction (L21, "plug in a value").
- The `data.frame` column name must match the predictor name exactly: `passengers_lag1`.
- Optional: add `interval = "prediction"` for a 95% prediction interval (one week, a single value).
idea: The AR(1) prediction is $\hat\beta_0 + \hat\beta_1 \times 33{,}000$.
walk:
- Do it by hand with the (c) coefficients, then check with `predict`.
pitfall:
- Using `interval = "confidence"`. That's for the **average** week with 33,000 the week before, not one week.

### box: Problem 3(e) · Forecast week 35
question: The data have 34 weeks, $y_1, \dots, y_{34}$. What number of passengers would you predict for week 35?
code:
```r
y[n]                                   # week 34, the last observed value
predict(ar1, data.frame(passengers_lag1 = y[n]))
```
explain:
- **Concept check:** $\hat Y_{35} = \hat\beta_0 + \hat\beta_1 Y_{34}$. Plug in the **last observed** value (L21, eggs week 53).
- This is one step ahead, so you plug in a real observed number, not a prediction. (Week 36 would need $\hat Y_{35}$ plugged back in.)
idea: A forecast is a prediction where the input is the most recent data point.
walk:
- Find $y_{34}$ (the last row of the file) → plug in → report a whole number of passengers.
pitfall:
- Plugging in week 33 (`y[n-1]`), or the mean of the series.
- Using the 33,000 from (d). That was a made-up week.
