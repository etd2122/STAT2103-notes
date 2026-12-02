---
id: L21
date: 2026-12-02
title: Time series: correlated errors, autoregressive models and correlograms
pdf: notes/2026-12-02-time-series.pdf
slides: notes/2026-12-02-time-series-R.pdf
part: Part II
topics: special topics, independence assumption, correlated errors, sequential data, spatial data, time series, residuals in order, lagged residuals, lag plot, clusters of positive and negative residuals, positive correlation, OLS still unbiased, inference not valid, autoregressive model, AR(1), AR(2), AR(p), regress Y on itself, centered model, autocorrelation, lag, lag 1 autocorrelation, lag 2 autocorrelation, lag 0 autocorrelation, correlogram, acf, partial autocorrelation, pacf, trails off, cuts off, how many lags, dashed lines, random chance band, forecasting, prediction interval, sequential forecasts, egg prices, temperature, lm with lagged column, shift, plot_acf, plot_pacf, ldbiased
summary: Back to the **independence** assumption from linear regression. With data collected **in order** (over time or across space), the errors can be correlated. Check by plotting **residuals in order** (runs of all-positive or all-negative values mean positive correlation) or **residual $i$ vs residual $i+1$** (a diagonal shape instead of a blob). Correlated errors leave the OLS estimates **unbiased** but make the **standard errors, confidence intervals and tests invalid**. Then a new kind of model: an **autoregressive** model predicts $Y_t$ from its own past values. **AR(1)**: $Y_t = \beta_0 + \beta_1 Y_{t-1} + \varepsilon_t$; **AR(2)** adds $Y_{t-2}$. The **autocorrelation** at lag $k$ is the correlation between values $k$ steps apart; the **partial autocorrelation** at lag $k$ is the **extra** association after accounting for the lags in between. For an AR($p$) model, the autocorrelations **trail off** but the partial autocorrelations **cut off after lag $p$**, so the partial correlogram suggests how many lags to include. Bars outside the dashed lines are too big to be random chance. Forecasting several steps ahead means plugging predictions back in, which piles up uncertainty. In R: `acf()`, `pacf()`, and `lm()` on a lagged column; in Python: `plot_acf`, `plot_pacf`, `.shift(1)`.
takeaways:
- **When to worry about independence:** data with **sequential structure**: measurements over **space** (adjacent neighborhoods, neighboring fields) or **time** (a time series).
- **Residuals in order:** clusters of all-positive or all-negative residuals → **positive correlation** (positive errors followed by positive, negative by negative).
- **Lagged residual plot** ($\hat e_i$ vs $\hat e_{i+1}$): independent → **symmetric blob**; correlated → **diagonal shape**.
- **Consequences of correlated errors:** $\hat\beta_0, \hat\beta_1$ are **still unbiased** (right on average), but other methods can be closer for an individual data set, and **inference is not valid**: can't use the usual confidence intervals or hypothesis tests. Fix: a model that **allows correlated errors**.
- **Autoregressive model:** regress $Y$ on **itself** at an earlier time. **AR(1):** $Y_t = \beta_0 + \beta_1 Y_{t-1} + \varepsilon_t$. **AR(2):** add $\beta_2 Y_{t-2}$. Centered form: $Y_t - \mu = \beta_1(Y_{t-1} - \mu) + \varepsilon_t$ with $\mu = E(Y)$. Can fit with least squares.
- **Lag $k$ autocorrelation** = correlation between values $k$ steps apart, $(y_1, y_{1+k}), (y_2, y_{2+k}), \dots$ With $n$ values there are only $n - k$ pairs. **Lag 0 is always 1.**
- **AR(1) still has nonzero lag 2, 3, … autocorrelations**: $Y_t$ and $Y_{t-2}$ are linked through $Y_{t-1}$. With $\beta_1 > 0$ they're all positive and **trail off** as the lag grows.
- **Partial autocorrelation at lag 2** = the **extra** association between $Y_t$ and $Y_{t-2}$ beyond what's explained by $Y_{t-1}$ ("does adding $Y_{t-2}$ help, when we already use $Y_{t-1}$?"). **Lag 1 partial = lag 1 regular.**
- **Signatures:** AR(1) → autocorrelation trails off, partial **cuts off after lag 1**. AR(2) → partial cuts off **after lag 2**. Look for the cutoff in the partial correlogram to pick the number of lags (one quick, simple strategy, not the only one).
- **Dashed lines:** how big a sample (partial) autocorrelation could be **just by random chance**. Bars **outside** → probably not chance → include that lag. Sample values are never exactly 0.
- **Predictions:** plug in a value for $Y_{t-1}$ (like any regression), or **forecast**: $\hat Y_{101} = \hat\beta_0 + \hat\beta_1 Y_{100}$, then $\hat Y_{102} = \hat\beta_0 + \hat\beta_1 \hat Y_{101}$, … **Risky:** uncertainty piles up, and the past pattern may not continue.
- **Egg prices (52 weeks):** acf trails off, pacf cuts off after lag 1 → AR(1). Fit: $\widehat{\text{price}}_t = 0.329 + 0.911\,\text{price}_{t-1}$. Last week \$3.80 → predict \$3.79 (95% PI \$3.55 to \$4.04). Week 53: \$3.37; week 54: \$3.40.
---

:::tip What's in the files
- **Handwritten notes** (16 pages): checking independence, why correlated errors break inference, autoregressive models, autocorrelation and partial autocorrelation, choosing the number of lags, and forecasting.
- **R slides** ("Lecture slides" card): the weekly egg price example with `acf`, `pacf`, `lm` on a lagged column and `predict`.
- **Python notebook** ([open it](examples/autoregression-python.html)): the same example in statsmodels, same estimates. Each R step below has the Python version next to it.
- The class data set (`eggs.csv`, 52 weekly prices) isn't on the site yet. Every number below is from the professor's printed output. The two concept figures marked "simulated" use made-up data to show the shapes; they aren't from class.
:::

## Back to the independence assumption

When we introduced the linear regression model, we stated a handful of assumptions, mostly about the **error terms** in the true model.

:::def Recall: the true model and its assumptions
$$y = \beta_0 + \beta_1 x + \varepsilon$$
Assumed: linearity, $E(\varepsilon) = 0$, **the $\varepsilon$'s are independent**, the $\varepsilon$'s have constant variance, $\varepsilon \sim$ Normal.
:::

Today is about the **independence** assumption. When we first studied these assumptions ([L08](#L08)), we said independence is something we only check if the observations have some kind of **sequential structure**:
- measurements taken physically **over space**: data about an infectious disease collected for a bunch of adjacent neighborhoods, or crop yields for fields that are physically next to each other;
- observations made sequentially **in time**: a **time series**.

### How to check: residuals in order

One way to detect sequential correlation in the error terms is to **plot the residuals in order** (residual vs data point #).

If there tend to be **clusters of all positive or all negative values**, that indicates **positive correlation**: positive errors tend to be followed by positive errors, and negative errors by negative.

### How to check: lagged residuals

We could also plot **"lagged" residuals**: the residual for data point $i$ vs the residual for data point $i + 1$, i.e. the pairs $(\hat e_i, \hat e_{i+1})$.

| what the lag plot looks like | meaning |
|---|---|
| a **symmetric blob** | residuals $i$ and $i + 1$ are **not** correlated → independent |
| a **diagonal shape** | suggests **correlation** |

[![Simulated. Top: residuals plotted in order. Independent errors (left) bounce around 0 with no pattern; positively correlated errors (right) come in long runs above and below 0. Bottom: each residual against the next one. Independent errors form a round blob (correlation 0.01); correlated errors line up along a rising diagonal (correlation 0.74).](img/notes/timeseries-residual-checks.png)](img/notes/timeseries-residual-checks.png)

:::r Both plots in R (not in the notes)
```
e <- resid(model)
n <- length(e)
plot(e, type = "b", xlab = "data point #", ylab = "residual"); abline(h = 0)
plot(e[1:(n-1)], e[2:n], xlab = "residual i", ylab = "residual i+1")
```
:::

This only means something if the rows are **in the order they were collected** (time or position). Sorting the data by $x$ first would destroy the pattern you're looking for.

### Consequences of correlated errors

:::def If the errors are correlated
- **OLS estimators $\hat\beta_0, \hat\beta_1$ are still unbiased.** They give the right answer "on average": if we collected many sample data sets and fit a separate regression to each, the averages of the intercepts and the slopes would be very close to the true values.
- But being correct on average **doesn't make least squares the best choice**. Other methods can give estimates that tend to be **closer to the truth for individual data sets**.
- **Inference is not valid.** We can't use the usual **confidence intervals or hypothesis tests** based on the OLS model.
:::

**What to do instead:** use a model that specifically **allows correlation in the error terms**. Before seeing how that works for regression models, we first discuss **sequential data in general**.

:::tip Why inference breaks (not in the notes)
With positive correlation, neighboring observations repeat a lot of the same information, so 50 correlated points carry less information than 50 independent ones. The usual standard errors assume every point is new information, so they come out **too small**: intervals too narrow, p-values too small, too many "significant" results.
:::

## Autoregressive models

For now, imagine we have **one single variable** $Y$ and we're interested in how its value **changes over time**. Instead of having separate $X$ variables as predictors, our predictor is the **previous value of the same variable**: we predict $Y$ using its own historical values.

:::formula Autoregressive model of order 1, AR(1) ★
$$Y_t = \beta_0 + \beta_1 Y_{t-1} + \varepsilon_t$$
- $Y_t$: the value at time $t$
- $Y_{t-1}$: the value at time $t - 1$ (the previous value)
- $\varepsilon_t$: random error

**"Auto"** because we're regressing the $Y$ variable **on itself**, just at a different point in time.
:::

:::example Daily temperature
$Y_t$ = temperature on day $t$. To predict tomorrow's temperature, the model uses a **linear function of today's temperature**:

tomorrow's temp = (linear function of today's temp) + error

The slope $\beta_1$ relates $Y_{t-1}$ to $Y_t$: today's temperature to tomorrow's.
:::

:::formula Centered form
In time series, we sometimes **"center"** the $y$ values first by subtracting off the overall average. The same model is often written
$$Y_t - \mu = \beta_1 (Y_{t-1} - \mu) + \varepsilon_t, \qquad \mu = E(Y)$$
This is still a linear model with a slope and an intercept, just a slightly different way of presenting it.
:::

:::tip Connecting the two forms (not in the notes)
Multiply out: $Y_t = \mu(1 - \beta_1) + \beta_1 Y_{t-1} + \varepsilon_t$. So $\beta_0 = \mu(1 - \beta_1)$, and $\mu = \beta_0 / (1 - \beta_1)$ is the level the series keeps coming back to. For the egg prices below: $0.329 / (1 - 0.911) \approx \$3.71$.
:::

**Fitting:** many techniques exist for estimating $\beta_0$ and $\beta_1$. One straightforward option is **ordinary least squares**: make a column of lagged values and run `lm`.

This strategy uses the fact that the **future value depends on past values in a predictable way**.

## Autocorrelation

That kind of pattern over time is called **autocorrelation**: "auto" because the variable is **correlated with itself** at a different point in time.

**Before:** with two variables, the data were pairs $(x_i, y_i)$.
- positive correlation: if $x_i > \bar x$, usually $y_i > \bar y$
- negative correlation: if $x_i > \bar x$, usually $y_i < \bar y$

There's a theoretical correlation, a property of the random variables and their probability distributions (like $E(X)$), and a **sample** version we calculate from data (like a sample mean). The true (population) value $\ne$ the sample value.

:::formula Sample correlation coefficient
$$r = \frac{\sum_{i=1}^n (y_i - \bar y)(x_i - \bar x)}{\sqrt{\sum_{i=1}^n (y_i - \bar y)^2 \sum_{i=1}^n (x_i - \bar x)^2}}$$
:::

Now $Y$ is correlated with **itself**. Split the data into two offset copies, "temp on day $t$" and "temp on day $t + 1$", and calculate the sample correlation of those two lists: $\text{corr}(Y_t, Y_{t+1})$.

| $n = 5$ values | pairs |
|---|---|
| $y_1, y_2, y_3, y_4, y_5$ | $(y_1, y_2), (y_2, y_3), (y_3, y_4), (y_4, y_5)$ |

Only **4 pairs**: organized this way, the number of pairs is **smaller than $n$**.

### Correlation further apart

If the temperatures on consecutive days are correlated, you'd also expect today's temperature to have some correlation with the temperature **2 days ago**.

If $Y_t = \beta_1 Y_{t-1} + \beta_0 + \varepsilon_t$, then $Y_1$ is related to $Y_2$, and $Y_2$ is related to $Y_3$, **so $Y_1$ and $Y_3$ are also related**. Even though the model only writes $Y_t$ as depending on $Y_{t-1}$, values further apart are still related **through the days in between**. They won't look totally independent.

Eventually, the relationship should **weaken** for values far enough apart in time: knowing the temperature 3 weeks ago probably doesn't help predict tomorrow's.

:::def Lag
The **spacing between observations** we're correlating.
- **Lag 1 autocorrelation:** $\text{corr}(Y_t, Y_{t+1})$, values **one** step apart: $(y_1, y_2), (y_2, y_3), (y_3, y_4), (y_4, y_5)$.
- **Lag 2 autocorrelation:** values **two** steps apart: $(y_1, y_3), (y_2, y_4), (y_3, y_5)$. How correlated are the temperatures two days apart?
- **Lag 0 autocorrelation = 1 always**: the correlation of $Y$ with an identical copy of itself (no offset).
:::

For the AR(1) model (eqn 1), $Y_t$ explicitly depends on $Y_{t-1}$, so there is **lag 1 autocorrelation by definition**. We'd **also** expect nonzero lag 2 and lag 3 autocorrelations.

- If $\beta_1 > 0$: positive association between $Y_t$ and $Y_{t+1}$, so $\text{corr}(Y_t, Y_{t+1}) > 0$.
- Also $\text{corr}(Y_t, Y_{t+2}) > 0$ and $\text{corr}(Y_t, Y_{t+3}) > 0$, though maybe not as large.

:::def Correlogram
A plot of the autocorrelations at each lag value (bars at lag 0, 1, 2, …). For the autoregressive model, the correlogram should show the autocorrelations **trailing off** for larger lags: less association for days spaced further apart.
:::

## More lags: AR(2)

Just like linear regression models can have multiple predictors, autoregressive models can too. The "additional predictor" is the **same variable at a different lag**.

:::formula AR(2)
$$Y_t = \beta_0 + \beta_1 Y_{t-1} + \beta_2 Y_{t-2} + \varepsilon_t$$
temp tomorrow ($Y_t$) from temp today ($Y_{t-1}$) **and** yesterday ($Y_{t-2}$).
:::

Maybe including $Y_{t-2}$ improves the model for $Y_t$; maybe not. As always, there's no guarantee that adding predictors makes the model meaningfully better. But for some time series, the dependence over time is more complicated and is better described with additional lagged values.

| name | predictors |
|---|---|
| **AR(1)**, "autoregressive model of order 1" | $Y_{t-1}$ |
| **AR(2)** | $Y_{t-1}$ and $Y_{t-2}$ |
| **AR(3)** | $Y_{t-1}$, $Y_{t-2}$ and $Y_{t-3}$ |

## Partial autocorrelation

**How many predictors to include?** Conceptually the same question as in multiple regression ([L15](#L15)): does including yesterday's temperature **meaningfully improve** our ability to predict tomorrow's, **in a model that already includes today's**?

:::def Partial autocorrelation ★
The **lag 2 partial autocorrelation** describes how much **extra** yesterday's temperature tells us about tomorrow's, when we already know today's: the extra association between $Y_t$ and $Y_{t-2}$ **in addition to** the association due to $Y_{t-1}$. ($Y_t$ and $Y_{t-2}$ are associated anyway, because they're both related to $Y_{t-1}$.)

| lag | partial autocorrelation measures |
|---|---|
| 1 | **same as the regular lag 1 autocorrelation** (no values in between to account for) |
| 2 | association between $Y_t$ and $Y_{t-2}$, accounting for $Y_{t-1}$ |
| 3 | association between $Y_t$ and $Y_{t-3}$, accounting for $Y_{t-1}$ **and** $Y_{t-2}$ |
:::

- If the true model is AR(1), $Y_{t-2}$ isn't needed, so the lag 2 partial autocorrelation $\approx 0$ (not exactly 0 in sample data).
- A **large** lag 2 partial autocorrelation suggests $Y_{t-2}$ **is** needed.

:::tip Partial autocorrelation = a coefficient in a bigger regression (not in the notes)
The lag 2 partial autocorrelation is (approximately) $\hat\beta_2$ in the AR(2) fit $Y_t = \beta_0 + \beta_1 Y_{t-1} + \beta_2 Y_{t-2} + \varepsilon_t$. Same idea as a slope in multiple regression: the effect of one predictor **holding the others fixed**.
:::

### The signatures: trail off vs cut off

:::formula Reading the correlograms ★
| true model | autocorrelation (acf) | partial autocorrelation (pacf) |
|---|---|---|
| **AR(1)** | trails off | big at lag 1, **≈ 0 for lag ≥ 2** (cuts off after 1) |
| **AR(2)** | trails off | nonzero at lags 1 and 2, **≈ 0 for lag ≥ 3** (cuts off after 2) |
| **AR($p$)** | trails off | **cuts off after lag $p$** |
:::

- **AR(1):** the true model only includes $Y_{t-1}$, so adding extra lag terms shouldn't help, and that's what the partial autocorrelation tries to indicate. The regular autocorrelations **trail off**; the **partial** ones **cut off abruptly**.
- **AR(2):** the lag 2 term is explicitly in the true model, so using $Y_{t-2}$ should improve the fit and the lag 2 partial is nonzero; nothing further helps.

[![Simulated, 400 time points each. Top row, AR(1): the autocorrelations start near 0.8 and shrink slowly over lags 1 to 12; the partial autocorrelations are large at lag 1 and inside the dashed band from lag 2 on. Bottom row, AR(2): the autocorrelations again shrink slowly; the partial autocorrelations are large at lags 1 and 2 and inside the band from lag 3 on.](img/notes/timeseries-acf-pacf-signatures.png)](img/notes/timeseries-acf-pacf-signatures.png)

### How many lag terms?

**One idea:** look for the **cutoff** in the plot of partial autocorrelations. Where it cuts off tells you how many lagged terms to include.

This is **not the only way**. Just like regular regression, there are many guidelines and procedures for choosing predictors. Its advantage: a **fairly quick and simple** judgment.

### How large is too large to dismiss?

**Complication:** with sample data, **none** of the (partial or regular) autocorrelations will be **exactly** zero. We need to decide **how large** a value must be to be meaningful.

:::def The dashed lines
Statistical theory says how big we'd expect these values to be **just due to random chance**, for lag terms that don't truly belong in the model. Most software draws **lines on the correlogram** marking that plausible range.
- Partial autocorrelation **outside** the dashed range → unlikely to be explained by random chance → we should **include** that lag term.
- Inside → plausibly just noise.
:::

:::tip Where the lines come from (not in the notes)
They're at about $\pm 1.96/\sqrt{n}$: the 95% range for a sample autocorrelation when the true one is 0. For the 52 egg prices that's $\pm 1.96/\sqrt{52} \approx \pm 0.27$, which matches the shaded band in the Python plots. It's a 95% band, so with 20 lags you'd expect about 1 bar to poke out by chance. A single small bar barely outside at lag 12 isn't strong evidence.
:::

## Making predictions and forecasts

**1. Plug in a value**, as we've been doing all along: what's the predicted temperature on a day when the previous day's was 75°F? Plug in $Y_{t-1} = 75$ and get $\hat Y_t$.

**2. Forecasts** that are explicitly sequential in time. Suppose we observe $Y_1, \dots, Y_{100}$:

:::formula Sequential forecasts
$$\hat Y_{101} = \hat\beta_0 + \hat\beta_1 Y_{100}$$
$$\hat Y_{102} = \hat\beta_0 + \hat\beta_1 \hat Y_{101}$$
Keep plugging in sequential predictions to forecast further into the future.
:::

:::def This is risky
- There's uncertainty about predicting $Y_{101}$.
- Predicting $Y_{102}$ has **extra** uncertainty, because we plug in $\hat Y_{101}$ and **don't know the true $Y_{101}$**.
- There's **no guarantee** the model for past observations will continue to be appropriate in the future.
:::

:::tip Where long forecasts end up (not in the notes)
Each step multiplies the distance from $\mu$ by $\hat\beta_1$: $\hat Y_{t+1} - \hat\mu = \hat\beta_1(\hat Y_t - \hat\mu)$. With $0 < \hat\beta_1 < 1$, forecasts drift back toward the long-run mean $\hat\mu = \hat\beta_0/(1 - \hat\beta_1)$. Eggs: \$3.37 → \$3.40 → … creeping up toward \$3.71. So far-ahead forecasts are just "the average," with a prediction interval that keeps widening.
:::

## In R: weekly egg prices

52 weeks of egg prices, stored as a single vector `eggs`.

[![The weekly egg price example (Python plots from the class notebook). Left: prices over 52 weeks, rising from about 4.00 dollars to a peak near 4.40 around week 17, then drifting down to about 3.35. Middle: autocorrelations start at 1 for lag 0, are about 0.83 at lag 1, and shrink slowly, staying above the shaded chance band through about lag 10. Right: partial autocorrelations, large at lag 1 (about 0.83) and inside the band from lag 2 on.](img/notes/timeseries-eggs-correlograms.png)](img/notes/timeseries-eggs-correlograms.png)

### The data

:::r Plot the series
```
plot(eggs, type="l", xlab="Week", ylab="Price", main="Weekly Egg Prices")
```
:::

`type="l"` draws a line instead of points, the usual way to show a time series.

:::py Plot the series
```
eggs = pd.read_csv("eggs.csv")
n = eggs.shape[0]
ax = seaborn.lineplot(x = range(n), y=eggs['x'])
ax.set(xlabel="Week", ylabel="Price", title="Weekly Egg Prices")
```
:::

The prices are in a column named `x`.

### Correlograms

:::r Autocorrelation
```
acf(eggs, main="Autocorrelation")
```
:::

- The **lag 0** autocorrelation is always 1.
- The **dashed blue lines** show how large the sample autocorrelations could reasonably be by random chance, if there were no autocorrelation in the true model.
- There **appears to be autocorrelation** in the egg prices beyond what we'd expect from chance: the bars start high and **trail off**.

:::r Partial autocorrelation
```
pacf(eggs, main= "Partial autocorrelation")
```
:::

- By default this plot **starts at lag 1** (no lag 0 bar).
- Unlike the regular autocorrelation plot, the partial autocorrelations for **lags 2 and beyond don't appear significantly different from zero**.
- This suggests the autocorrelation structure **only involves the first lag** → an **AR(1)** model.

:::py Correlograms
```
from statsmodels.tsa.stattools import acf, pacf
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

ax = plot_acf(eggs['x'], bartlett_confint=False)              # includes lag 0
ax = plot_acf(eggs['x'], bartlett_confint=False, zero=False)  # drops lag 0
ax = plot_pacf(eggs['x'], method="ldbiased", zero=False)
```
:::

- Python's `plot_acf` **includes lag 0** by default; `zero=False` drops it. The chance band is a **shaded region** instead of dashed lines.
- `bartlett_confint=False` makes the band a constant $\pm 1.96/\sqrt n$, like R's dashed lines.
- `method="ldbiased"` makes the partial autocorrelations match R's `pacf`. The specific meaning isn't important for us.

### Fitting the AR(1) model

We need to **arrange the data**: a column of this week's price and a column of the **previous** week's price. The first week has no previous value, so we lose one row: 52 prices → **51 pairs**.

:::r Make the lagged data frame
```
n<-length(eggs)

eggdata<-data.frame('eggprice' = eggs[2:n],
                    'eggprice_lag1' = eggs[1:n-1])
```
:::

| row | `eggprice` ($Y_t$) | `eggprice_lag1` ($Y_{t-1}$) |
|---|---|---|
| 1 | week 2 | week 1 |
| 2 | week 3 | week 2 |
| … | … | … |
| 51 | week 52 | week 51 |

:::tip Careful with 1:n-1 (not in the notes)
In R, `:` runs before `-`, so `1:n-1` is `(1:n) - 1` = `0, 1, …, 51`, not `1, …, 51`. It works here only because `eggs[0]` returns nothing. Write `eggs[1:(n-1)]` in your own code. The same slip in a loop, `for (i in 1:n-1)`, starts at `i = 0`, and `x[0]` silently gives an empty result instead of an error.
:::

:::r Fit with lm
```
est_model<-lm(eggprice~eggprice_lag1, data=eggdata)
summary(est_model)$coefficients
##                Estimate Std. Error   t value     Pr(>|t|)
## (Intercept)   0.3291812 0.28108759 1.171098 2.472229e-01
## eggprice_lag1 0.9112872 0.07272203 12.531102 6.754065e-17
```
:::

$$\widehat{\text{price}}_t = 0.329 + 0.911\,\text{price}_{t-1}$$

Each \$1 higher price last week goes with a \$0.91 higher predicted price this week. The lag coefficient is hugely significant (t = 12.53, p = $6.75 \times 10^{-17}$, row `eggprice_lag1`), matching the big lag 1 bar.

:::py Make the lagged column and fit
```
eggs['lagged_x'] = eggs['x'].shift(1)        # previous week's price; row 0 gets NaN
eggs_lagged = eggs.copy()
eggs_lagged = eggs_lagged.drop(labels=0, axis=0)   # drop the row with no previous value
model = sm.ols('x ~ lagged_x', data = eggs_lagged).fit()
model.summary()
#               coef    std err      t      P>|t|   [0.025   0.975]
# Intercept    0.3292     0.281   1.171    0.247   -0.236    0.894
# lagged_x     0.9113     0.073  12.531    0.000    0.765    1.057
# R-squared: 0.762   No. Observations: 51   Df Residuals: 49
```
:::

Same estimates as R. `.shift(1)` moves the column down one row, so each row holds the previous week's price. **No. Observations: 51**, not 52.

:::tip Reading the summary for an AR model (not in the notes)
- **R² = 0.762:** last week's price explains 76% of the week-to-week variation in price.
- **95% CI for the lag coefficient: (0.765, 1.057).** It includes 1. A coefficient of 1 would mean "next week = this week + noise" (a random walk), and you can't rule that out with 51 weeks.
- **Durbin-Watson: 1.904** is a test statistic for lag 1 correlation in the **residuals**; about 2 means none. Here the AR(1) term has soaked up the autocorrelation, so the leftover errors look independent.
:::

### Predictions

:::r Predict from last week's price
```
predict(est_model, data.frame('eggprice_lag1' = 3.80),
        interval="prediction")
##        fit      lwr      upr
## 1 3.792073 3.546536 4.037609
```
:::

When the previous week's price was \$3.80, we'd predict a price of **\$3.79**, with a 95% **prediction interval** of \$3.55 to \$4.04. Check: $0.329 + 0.911(3.80) = 3.792$.

:::r Forecast week 53, then week 54
```
y_hat_53 <- predict(est_model, data.frame('eggprice_lag1' = eggs[52]))
y_hat_53
##        1
## 3.365885

predict(est_model, data.frame('eggprice_lag1' = y_hat_53))
##        1
## 3.396469
```
:::

- **Week 53:** plug in the last observed price, `eggs[52]` → **\$3.37**.
- **Week 54:** plug in the **prediction** for week 53 → **\$3.40**. This is the risky sequential forecast: we don't know the true week 53 price.

:::py Predictions
```
model.predict(pd.DataFrame({'lagged_x': [3.80]}))
# 0    3.792073

est_price_53 = model.predict(pd.DataFrame({'lagged_x': [eggs['x'].iloc[-1]]}))
est_price_53
# 0    3.365885
model.predict(pd.DataFrame({'lagged_x': est_price_53}))
# 0    3.396469
```
:::

`.iloc[-1]` is the last row (week 52). For an interval in Python, use `model.get_prediction(new_df).summary_frame(alpha=0.05)` and read `obs_ci_lower`, `obs_ci_upper` (not in the notes).

:::tip Week 54's interval is wider than R shows (not in the notes)
Feeding `y_hat_53` into `predict(..., interval="prediction")` would give an interval as if week 53's price were **known** to be \$3.37. It ignores the uncertainty in $\hat Y_{53}$, so it's **too narrow**. That's the notes' "extra uncertainty" point: the honest two-step-ahead interval is wider.
:::

## R vs Python cheat sheet

| task | R | Python |
|---|---|---|
| plot the series | `plot(y, type="l")` | `seaborn.lineplot(x=range(n), y=df['x'])` |
| autocorrelations | `acf(y)` | `plot_acf(df['x'], bartlett_confint=False)` |
| partial autocorrelations | `pacf(y)` | `plot_pacf(df['x'], method="ldbiased", zero=False)` |
| lagged column | `y[1:(n-1)]` next to `y[2:n]` | `df['x'].shift(1)`, then drop row 0 |
| fit AR(1) | `lm(y ~ y_lag1, data = d)` | `sm.ols('x ~ lagged_x', data=d).fit()` |
| predict | `predict(m, data.frame(y_lag1 = 3.80), interval="prediction")` | `m.predict(pd.DataFrame({'lagged_x': [3.80]}))` |
| last value | `y[n]` | `df['x'].iloc[-1]` |

## Remember for the test

:::tip On the exam
1. Only check **independence** when the data have **sequential structure** (over time or across space).
2. **Residuals in order:** runs of same-sign residuals → **positive correlation**. **Lag plot** $(\hat e_i, \hat e_{i+1})$: blob = independent, **diagonal = correlated**.
3. Correlated errors: OLS estimates **still unbiased**, but **CIs and hypothesis tests are not valid** (and other methods can be more accurate).
4. **AR(1):** $Y_t = \beta_0 + \beta_1 Y_{t-1} + \varepsilon_t$. "Auto" = regress $Y$ on **itself**. AR(2) adds $Y_{t-2}$.
5. **Lag $k$ autocorrelation** = correlation of values $k$ apart; $n - k$ pairs. **Lag 0 is always 1.**
6. An AR(1) has nonzero lag 2, 3, … autocorrelations too (linked **through** the values in between). They **trail off**.
7. **Partial autocorrelation at lag $k$:** extra association with $Y_{t-k}$ after accounting for lags $1, \dots, k-1$. **Lag 1 partial = lag 1 regular.**
8. **AR($p$): acf trails off, pacf cuts off after lag $p$.** Pick the number of lags from the cutoff in the **partial** correlogram (quick and simple; not the only way).
9. Bars **outside the dashed lines** are too big to be chance → include that lag. Sample values are never exactly 0.
10. **Forecasting** $\hat Y_{102} = \hat\beta_0 + \hat\beta_1 \hat Y_{101}$ adds uncertainty at each step, and the past pattern may not continue.
11. **Eggs:** pacf cuts off after lag 1 → AR(1): $0.329 + 0.911\,\text{price}_{t-1}$. \$3.80 → \$3.79 (PI \$3.55 to \$4.04). Week 53 \$3.37, week 54 \$3.40. 52 weeks → **51** rows after lagging.
:::
