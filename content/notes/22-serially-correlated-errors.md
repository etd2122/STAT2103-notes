---
id: L22
date: 2026-12-07
title: Serially correlated errors: AR(1) error terms and generalized least squares
pdf: notes/2026-12-07-serially-correlated-errors.pdf
slides: notes/2026-12-07-serially-correlated-errors-R.pdf
part: Part II
topics: serially correlated errors, serial correlation, correlated error terms, independence assumption, omitted predictors, collisions example, AR(1) error terms, rho, autocorrelation of errors, white noise, w_t, E(epsilon) = 0, -1 ≤ rho ≤ 1, ordinary least squares, generalized least squares, GLS, gls, nlme, corAR1, form = ~1, Phi, REML, intervals, OLS vs GLS coefficients, diagnostic plots, residuals vs index, lagged residuals, pacf of residuals, workflow, forecasting with the last residual, sorted data, cautionary note, spurious autocorrelation
summary: Back to regression, $y_t = \beta_0 + \beta_1 x_t + \varepsilon_t$, when data are **collected in order** and the errors are **not independent**. Sometimes an **omitted predictor** (weather, road construction) explains it, and adding it fixes the problem. Often it doesn't, so we use a model that **allows correlated errors**. The common choice: **AR(1) error terms**, $\varepsilon_t = \rho\,\varepsilon_{t-1} + w_t$ with $w_t$ iid $N(0, \sigma^2)$ and $-1 \le \rho \le 1$ (no intercept, so $E(\varepsilon_t) = 0$). The coefficients are estimated by **generalized least squares** (GLS), which also estimates $\rho$. **Workflow:** fit OLS → check the residuals (in order, lag plot, `pacf`) → fit GLS with the matching structure, `gls(y ~ x, data, corr = corAR1(form = ~1))` from **nlme**. `Phi` in the output is $\hat\rho$; `intervals()` gives CIs. **Forecasting** the next point: $\hat y_{T+1} = \hat\beta_0 + \hat\beta_1 x_{T+1} + \hat\rho\,\hat e_T$. **Caution:** sorting rows by $y$ makes independent errors **look** correlated; only model serial correlation when the order really means something.
takeaways:
- **Correlated errors in regression:** with data collected **sequentially over time**, $y$ values next to each other can be **more similar than the $x$ values alone predict** (collisions this week and last week both unexpectedly high).
- **First try: add predictors.** The correlation can come from an **omitted predictor** that is itself similar week to week (weather, road construction). Sometimes adding it makes the errors look independent; often it doesn't.
- **AR(1) errors:** $\varepsilon_t = \rho\,\varepsilon_{t-1} + w_t$, $w_t \overset{iid}{\sim} N(0, \sigma^2)$. $\rho$ = lag 1 autocorrelation of the errors.
- **No intercept** in the error model so that $E(\varepsilon_t) = \rho E(\varepsilon_{t-1}) + E(w_t) = 0$. **Assume $-1 \le \rho \le 1$** because $\rho$ is a correlation.
- **OLS** minimizes $\sum (y_i - (\hat\beta_0 + \hat\beta_1 x_i))^2$. **GLS** minimizes a more complicated expression that **includes $\rho$** (exact form beyond the course). AR(1) is not the only possible structure, just a useful one.
- **Workflow:** fit OLS → check assumptions → determine the correlation structure of the residuals → fit the appropriate GLS model. (GLS residuals can still **look** correlated even when the model is right, so the usual diagnostics don't judge the GLS fit.)
- **In R:** `library(nlme)`; `gls(y ~ x, data = dat, corr = corAR1(form = ~1))`. Output `Phi` = $\hat\rho$ (Example 1: 0.919). `intervals(model, which = "coef")` gives 95% CIs.
- **Example 1:** OLS $-1.693 + 1.742x$; GLS $-1.163 + 1.669x$, slope CI (1.619, 1.720). Coefficients change a little.
- **Forecasting the next time point:** $\hat y_{T+1} = \hat\beta_0 + \hat\beta_1 x_{T+1} + \hat\rho\,\hat e_T$, where $\hat e_T = y_T - (\hat\beta_0 + \hat\beta_1 x_T)$ is the **last residual**. For an arbitrary, unspecified time point, the $\hat\rho\,\hat e_T$ term isn't needed.
- **Cautionary note (Example 2):** independent errors, but the rows were **sorted by $y$** → the residual plots and pacf look like AR(1). The ordering has no meaning, so modeling serial correlation would be **wrong**.
---

:::tip What's in the files
- **Handwritten notes** (14 pages): pages 1–8 recap last lecture ([L21](#L21): AR(1)/AR(2) models, autocorrelation, partial autocorrelation, the dashed lines, forecasting). **The new material starts on page 9** and is what this page covers.
- **R slides** ("Lecture slides" card): Example 1, fitting OLS, diagnosing AR(1) residuals and fitting `gls`; Example 2, the cautionary sorted data set.
- The data set `dat` isn't on the site, so every number below is from the professor's printed output. The two figures are the professor's plots, cut from the slides.
:::

## Recap: what carries over from L21

The first half of the notes reviews [L21](#L21). The pieces you need today:

- **AR(1):** $Y_t = \beta_0 + \beta_1 Y_{t-1} + \varepsilon_t$, a variable regressed on **itself** one step back.
- **Lag 1 autocorrelation** $= \text{corr}(Y_t, Y_{t-1})$. An AR(1) also has nonzero lag 2, 3, … autocorrelations (linked **through** the values in between), which **trail off**.
- **Partial autocorrelation** at lag $k$ = the **extra** association with $Y_{t-k}$ after accounting for the lags in between. AR(1) → the partial correlogram **cuts off after lag 1**.
- Bars **outside the dashed lines** are too big to be random chance.

Last time, $Y$ was the only variable. **Today, autocorrelation moves into the error term of an ordinary regression on $x$.**

## Correlated errors in a regression model

The main reason we introduced serial correlation: to handle violations of the linear regression assumption that the **error terms are independent**.

:::def The setup
$$y_t = \beta_0 + \beta_1 x_t + \varepsilon_t$$
Same regression model as always. The question: what if the $\varepsilon_t$'s are **not independent**?
:::

When data are **collected sequentially over time**, there may be time trends in $x$ and $y$ that the linear regression model doesn't describe. The result: **sequential $y$ values are more similar than we'd expect based on the $x$ values alone.**

:::example Highway collisions
Model the **number of collisions** on a highway each week using the **amount of traffic** as the predictor. If last week had an unexpectedly high number of collisions (a point well above the line), maybe this week will **also** be unexpectedly high. Then the error terms in the linear model are **correlated** instead of independent.
:::

### First fix to try: add predictors

Sometimes the correlation is really an **omitted predictor** that is itself similar from one week to the next:
- **Weather:** the unusually high collisions were partly due to weather conditions, and weather tends to be similar week to week.
- **Road construction:** construction affects collisions, and whether there's construction is similar week to week.

In some cases, adding predictors like these makes the error terms **no longer appear correlated**. Often, though, we can't resolve it that way.

**Otherwise:** fit a linear model that specifically **allows correlation structure in the error terms**. With sequential observations $(x_1, y_1), \dots, (x_T, y_T)$:
$$y_t = \beta_0 + \beta_1 x_t + \varepsilon_t$$

:::tip Why the omitted predictor shows up in the errors (not in the notes)
Everything the model leaves out lands in $\varepsilon_t$. If weather is left out, $\varepsilon_t$ contains a "weather effect." Weather this week resembles weather last week, so $\varepsilon_t$ resembles $\varepsilon_{t-1}$. Put weather into the model and that shared piece leaves the error term.
:::

## AR(1) error terms

:::formula AR(1) errors ★
$$\varepsilon_t = \rho\,\varepsilon_{t-1} + w_t, \qquad w_t \overset{iid}{\sim} N(0, \sigma^2)$$
- The error terms are a **linear function of the previous error term**, plus **independent** random error $w_t$.
- $\rho$: the **lag 1 autocorrelation** of the errors.
:::

**Why write it this way** instead of $\varepsilon_t = \beta_0 + \beta_1 \varepsilon_{t-1}$?

**1. No intercept**, because we still want the errors to have expected value 0. If $E(\varepsilon_{t-1}) = 0$:
$$E(\varepsilon_t) = E(\rho\,\varepsilon_{t-1} + w_t) = \rho\,E(\varepsilon_{t-1}) + E(w_t) = 0 + 0 = 0$$
So we can assume $E(\varepsilon_t) = 0$ for all $t$.

**2. The coefficient is called $\rho$** because we specifically assume it's a **valid correlation**:
$$-1 \le \rho \le 1$$
(Technically, if $|\rho| > 1$ it creates problems with the assumption that the errors all have the **same variance**, but you aren't required to know that.)

:::tip Where the constant-variance problem comes from (not in the notes, not required)
Take the variance of both sides: $\text{var}(\varepsilon_t) = \rho^2\,\text{var}(\varepsilon_{t-1}) + \sigma^2$. If every error has the same variance $v$, then $v = \rho^2 v + \sigma^2$, so $v = \sigma^2 / (1 - \rho^2)$. That's only a positive number when $|\rho| < 1$. With $|\rho| > 1$ the variance would keep growing over time.
:::

:::tip How the errors are related further apart (not in the notes)
Substituting the model into itself: $\varepsilon_t = \rho^2 \varepsilon_{t-2} + \rho w_{t-1} + w_t$, so the lag $k$ autocorrelation of AR(1) errors is $\rho^k$. With $\hat\rho = 0.919$ (Example 1): lag 2 ≈ 0.845, lag 5 ≈ 0.656. That's the "trails off" pattern from L21, and only the lag 1 **partial** autocorrelation is large.
:::

## Generalized least squares

:::def OLS vs GLS ★
- **Ordinary least squares (OLS):** $\hat\beta_0, \hat\beta_1$ minimize $\sum_{i=1}^n \big(y_i - (\hat\beta_0 + \hat\beta_1 x_i)\big)^2$.
- **Generalized least squares (GLS):** finds $\hat\beta_0, \hat\beta_1$ that minimize a **more complicated expression that includes $\rho$**. It's how we build the correlated errors into the fitting.
:::

- The exact expression GLS minimizes is **beyond the scope of the course**. It involves **estimating $\rho$**, the autocorrelation of the residuals.
- **Other correlation structures** in the error terms are possible. AR(1) isn't the only option, but it's often useful, so that's the focus.

:::tip The intuition behind GLS (not in the notes)
With positive $\rho$, two neighboring points partly repeat the same information. OLS treats all $n$ points as $n$ separate pieces of evidence; GLS accounts for the overlap. A useful picture: subtract $\rho$ times the previous row from each row ($y_t - \rho y_{t-1}$ and $x_t - \rho x_{t-1}$). The errors become $\varepsilon_t - \rho\varepsilon_{t-1} = w_t$, which are independent, so ordinary least squares on the transformed rows is valid. That's (essentially) the "transform the data" method the notes mention but don't study.
:::

## Practical details

**1. GLS residuals may still look correlated, even when the model is correct.** Our usual diagnostic tools aren't always helpful for assessing a fitted GLS model. Methods exist to transform the data so the familiar diagnostics **can** be used, but we won't study those.

:::formula The workflow ★
1. Fit an **OLS** model.
2. **Check the assumptions** (residuals in order, lagged residuals).
3. **Determine the correlation structure** of the residuals (`pacf`: cutoff after lag 1 → AR(1)).
4. Fit the appropriate **GLS** model.
:::

**2. Forecasting.** As with autoregressive models, be mindful of autocorrelation when making sequential predictions for $y$.

We observe $(x_1, y_1), \dots, (x_T, y_T)$ and want a prediction $\hat y_{T+1}$ for a given $x_{T+1}$: the **next** $y$ after the final observed point. Then we need to consider the **residual for the final data point**:
$$y_{T+1} = \beta_0 + \beta_1 x_{T+1} + \varepsilon_{T+1} = \beta_0 + \beta_1 x_{T+1} + \rho\,\varepsilon_T + w_{T+1}$$

:::formula Forecasting the next point ★
$$\hat y_{T+1} = \hat\beta_0 + \hat\beta_1 x_{T+1} + \hat\rho\,\hat e_T$$
- $\hat\rho$: estimated $\text{corr}(\varepsilon_t, \varepsilon_{t-1})$
- $\hat e_T = y_T - (\hat\beta_0 + \hat\beta_1 x_T)$: the residual for the last point $(x_T, y_T)$
:::

If we want to predict $y$ at an **arbitrary, unspecified time point** for a specific $x$ value, this extra term is **not necessary**: just use $\hat\beta_0 + \hat\beta_1 x$.

:::tip Why the residual helps (not in the notes)
$w_{T+1}$ is unpredictable noise with mean 0, but $\rho\,\varepsilon_T$ isn't: we can estimate it. If the last point sat **above** the line ($\hat e_T > 0$) and $\hat\rho > 0$, the next point probably sits above the line too, so the forecast is nudged up. For a random time point we don't know the neighboring residual, so the best guess for its error is 0.
:::

:::tip A forecast with Example 1's numbers (made up x and residual, not in the notes)
Suppose the last residual is $\hat e_T = 1.2$ (the last few residuals in Example 1 are around +1.2) and the next $x$ is 10. Then $\hat y_{T+1} = -1.163 + 1.669(10) + 0.919(1.2) = 15.53 + 1.10 = 16.63$, versus 15.53 from the line alone.
:::

## Example 1 in R

40 sequential points stored in `dat` with columns `x` and `y`.

[![The professor's plots for Example 1. Top left: y rises steadily with x from about 2 to 14. Top right: OLS residuals plotted in order wander in long runs, mostly negative between points 6 and 28 and positive from about 29 to 40. Bottom left: residual i against residual i+1 lies along a rising diagonal. Bottom right: the partial autocorrelation of the residuals is about 0.8 at lag 1, far above the dashed line, and inside the dashed lines from lag 2 on.](img/notes/serialcorr-example1.png)](img/notes/serialcorr-example1.png)

### Step 1: fit OLS

:::r Fit ordinary least squares
```
ols_model<-lm(y~x, data = dat)
```
:::

### Step 2: check the residuals

:::r Residuals in order
```
plot(ols_model$residuals, type="l", xlab='index',
     ylab='residual', main = "Residuals vs. Index")
points(ols_model$residuals)
abline(h=0, lty=2, col="gray")
```
:::

- `type="l"` draws the line connecting the residuals; `points()` adds the circles on top; `abline(h=0)` adds the dashed reference line at 0.
- What you see: **long runs** below 0 then above 0 → **positive correlation**.

:::r Residual i vs residual i+1
```
n<-length(ols_model$residuals)
plot(x = ols_model$residuals[1:n-1],
     y = ols_model$residuals[2:n],
     xlab='residual i', ylab='residual i+1',
     main = "Residuals vs. Lagged Residuals")
abline(h=0, lty=2, col="gray")
abline(v=0, lty=2, col="gray")
```
:::

- `residuals[1:n-1]` against `residuals[2:n]` pairs each residual with the **next** one.
- What you see: a **rising diagonal**, not a blob → residuals next to each other are positively correlated.
- Same R slip as last time: `1:n-1` is `(1:n) - 1`, i.e. `0, 1, …, n-1`. It works only because index 0 returns nothing. Write `1:(n-1)` in your own code ([L21](#L21)).

### Step 3: determine the correlation structure

:::r Partial autocorrelation of the residuals
```
pacf(ols_model$residuals, main = "OLS model residuals")
```
:::

- Lag 1 is about **0.8**, far outside the dashed lines; lags 2 and up are **inside** them.
- **Cuts off after lag 1** → the residuals look **AR(1)**.

### Step 4: fit GLS with AR(1) errors

:::r Generalized least squares
```
install.packages("nlme") #install if necessary
library(nlme)
new_model<-gls(y~x, data = dat, corr = corAR1(form = ~1))
```
:::

- `gls` = **generalized least squares**, from the **nlme** package. Same formula as `lm`.
- `corr =` specifies the **correlation structure** of the errors. `corAR1` = AR(1).
- `form = ~1` (not in the notes): use the **row order** of the data as the time order. So the rows have to be in time order.

:::r The gls output
```
new_model
## Generalized least squares fit by REML
##   Model: y ~ x
##   Data: dat
##   Log-restricted-likelihood: -28.57895
##
## Coefficients:
## (Intercept)           x
##   -1.163488    1.669038
##
## Correlation Structure: AR(1)
##  Formula: ~1
##  Parameter estimate(s):
##      Phi
## 0.919238
## Degrees of freedom: 40 total; 38 residual
## Residual standard error: 1.191586
```
:::

- **`Phi` = 0.919** is the estimate of the **lag 1 autocorrelation**: $\hat\rho = 0.919$. Very strong positive correlation, matching the 0.8 bar in the pacf.
- Fitted line: $\hat y = -1.163 + 1.669x$.
- **40 total, 38 residual** df: two coefficients estimated, as in SLR.
- "**REML**" and the log-restricted-likelihood are about how `gls` does the estimation; not something we interpret (not in the notes).

:::r Compare with OLS
```
new_model$coefficients
## (Intercept)           x
##   -1.163488    1.669038
ols_model$coefficients
## (Intercept)           x
##   -1.693047    1.742450
```
:::

The coefficients are **slightly different** from OLS. That fits L21: OLS is still unbiased with correlated errors, so it shouldn't be wildly off, but GLS uses the correlation and tends to be closer for an individual data set.

| | intercept | slope |
|---|---|---|
| OLS | −1.693 | 1.742 |
| GLS, AR(1) errors | −1.163 | 1.669 |

:::r Confidence intervals
```
intervals(new_model, which = "coef")
## Approximate 95% confidence intervals
##
##  Coefficients:
##                  lower      est.     upper
## (Intercept) -2.671439 -1.163488 0.3444635
## x            1.618576  1.669038 1.7195001
```
:::

- Slope: 95% CI **(1.619, 1.720)**. Doesn't include 0 → strong evidence of a positive relationship, **now with inference that accounts for the correlated errors**.
- Intercept: (−2.671, 0.344), includes 0.
- `which = "coef"` asks for the coefficients only (`intervals` can also give intervals for $\rho$ and $\sigma$; not in the notes).

:::tip Why not just use confint(ols_model)? (not in the notes)
With positively correlated errors, OLS standard errors are usually **too small**, so its intervals are too narrow and its p-values too small ([L21](#L21)). The GLS intervals are the ones that are valid under AR(1) errors. Notice "Approximate" in the output: these come from large-sample theory, not an exact t distribution.
:::

## Example 2: a cautionary note

[![The professor's plots for Example 2. Top left: y rises with x, with a lot of scatter. Top right: OLS residuals in row order drift upward from about minus 5 to plus 5, mostly negative early and positive late. Bottom left: residual i against residual i+1 shows a loose rising pattern. Bottom right: the partial autocorrelation is about 0.5 at lag 1, above the dashed line, and inside the lines after that.](img/notes/serialcorr-example2.png)](img/notes/serialcorr-example2.png)

Same steps: fit OLS, look at the diagnostic plots. They suggest the errors are **positively correlated**, and the pacf (only lag 1 outside the lines) suggests **AR(1)** structure.

:::def But that isn't true ★
This is a **simulated** data set with **independent** error terms. After the data were generated, the points were **sorted in ascending order of $y$**. The ordering has **no real meaning**, so it would be **incorrect** to model the data as though there were sequential correlation in the process that generated it.
:::

:::tip Why sorting by y creates fake autocorrelation (not in the notes)
A point with a large $y$ tends to have a large residual (it's high partly **because** its error is positive). Sort by $y$ and the negative residuals collect near the start and the positive ones near the end, so neighbors look alike, exactly like the runs in the plot. Nothing about time is involved. **Rule:** the residual-order plots, the lag plot and the pacf only mean something when the row order is the **order the data were collected** (time or space). Before fitting `gls`, ask whether the order is real.
:::

## Remember for the test

:::tip On the exam
1. Data collected **in sequence** can have **correlated errors**: neighboring $y$'s more alike than $x$ alone predicts (collisions this week and last week both high).
2. Try **adding predictors** first (weather, construction): the correlation can come from an **omitted variable** that's similar from one period to the next. If that doesn't work, use a model that **allows correlated errors**.
3. **AR(1) errors:** $\varepsilon_t = \rho\,\varepsilon_{t-1} + w_t$, $w_t$ iid $N(0, \sigma^2)$. $\rho$ = lag 1 autocorrelation of the errors.
4. **No intercept** → $E(\varepsilon_t) = 0$. **$-1 \le \rho \le 1$** because it's a correlation.
5. **GLS** minimizes an expression that includes $\rho$ (details not needed); OLS minimizes the sum of squared residuals. AR(1) is one of several possible structures.
6. **Workflow:** OLS → check residuals → find the structure (pacf cutoff) → fit GLS. GLS residuals can still look correlated even when the model is right.
7. **R:** `library(nlme)`, `gls(y ~ x, data = dat, corr = corAR1(form = ~1))`. **`Phi` = $\hat\rho$**. `intervals(model, which = "coef")` for CIs.
8. **Example 1:** $\hat\rho = 0.919$; OLS $-1.693 + 1.742x$ vs GLS $-1.163 + 1.669x$; slope CI (1.619, 1.720).
9. **Forecast the next point:** $\hat y_{T+1} = \hat\beta_0 + \hat\beta_1 x_{T+1} + \hat\rho\,\hat e_T$ with the **last residual** $\hat e_T$. An unspecified time point doesn't need the extra term.
10. **Sorted data can fake autocorrelation.** Only model serial correlation when the order of the rows **means something**.
:::
