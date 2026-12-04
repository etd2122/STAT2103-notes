---
id: L20
date: 2026-11-30
title: Logistic regression, part 2: assumptions, deviance, chi-squared tests and calibration
pdf: notes/2026-11-30-logistic-regression-2.pdf
slides: notes/2026-11-30-logistic-regression-2-R.pdf
part: Part II
topics: logistic regression assumptions, logistic shape, monotone, strictly increasing, strictly decreasing, non-monotone relationship, checking the assumption, independence, conditional independence, no error term, credit card fraud, sequential data, multicollinearity, influential points, goodness of fit, no R squared, deviance, null model, null deviance, residual deviance, analysis of deviance, chi-squared test, chi-square, likelihood ratio test, LLR p-value, degrees of freedom, full and reduced model, nested models, anova test Chisq, calibration, observed fraction, buckets, deciles, glm, family binomial, predict type response, statsmodels logit, predict, loglike, scipy stats chi2, self-esteem, reading score
summary: Logistic regression **assumes** $P(Y = 1 \mid x)$ follows the S-shaped logistic curve, so the probability can only go **up** with $x$ (if $\beta_1 > 0$) or only **down** (if $\beta_1 < 0$). A relationship that rises and then falls breaks that assumption. The other key assumption is **independence** of the $Y$ values given $x$ (there's no error term $\varepsilon$ any more). Collinearity and influential points still cause trouble. To judge fit we drop $R^2$ and use the **deviance** (smaller = closer fit). The difference in deviances between two nested models, compared to a $\chi^2$ distribution with df = the difference in df, tests whether the extra predictors help, just like an F test. **Calibration** asks whether predicted probabilities match observed frequencies; with mostly distinct $x$ values, group the observations into buckets (e.g. deciles) of $\hat p$. In R: `glm(..., family = "binomial")`, `predict(..., type = "response")`, `anova(..., test = "Chisq")`. In Python: `sm.logit(...).fit()`, `.predict()`, and deviance $= -2 \times$ log-likelihood.
takeaways:
- **Shape assumption:** the true $P(Y = 1 \mid x)$ has the logistic (S) shape. It can only be **strictly increasing** ($\beta_1 > 0$) or **strictly decreasing** ($\beta_1 < 0$) in $x$. If the probability goes up and then down (driving test vs age), logistic regression can't describe it.
- **Checking the shape:** harder than in linear regression because $y$ is only 0 or 1. Compare the fraction of $Y = 1$ across $x$ intervals, or plot $x$ separately for $Y = 0$ and $Y = 1$ (histogram/boxplot).
- **Independence:** the $Y$ values are independent **given $x$**. There is no error term in the logistic model, so it's not stated about $\varepsilon$. Watch for sequential data (stolen-card transactions).
- **Still problems:** exact collinearity → can't fit; approximate collinearity → large uncertainty in coefficients; $x$ values far from the rest → influential points.
- **No $R^2$, no SSR:** we aren't estimating $y$. Use the **deviance**: disagreement between the $\hat p_i$ and the observed 0/1 $y_i$. **Smaller is better.** Deviance $= -2 \times$ log-likelihood.
- **Null model** = all slopes 0, same $\hat p$ for everyone. Test $H_0$: all slopes $= 0$ with test statistic **null deviance − model deviance**, compared to $\chi^2$ with df $= p$ (number of predictors).
- **Nested models:** test statistic = **deviance(reduced) − deviance(full)**, df = **df(reduced) − df(full)** = number of extra predictors. Model df $= n - p - 1$.
- **Small p-value → reject $H_0$:** at least one of the tested predictors improves prediction of $P(Y = 1)$, **in a model that already includes** the others.
- **Calibration:** among observations with $\hat p \approx 0.75$, about 75% should have $Y = 1$. Won't match exactly (randomness). With few repeated $x$ values, bucket the $\hat p_i$ (e.g. deciles) and compare each bucket's fraction of $Y = 1$.
- **R:** `glm(y ~ x, family = "binomial", data = dat)`. `predict()` gives **log odds** by default; add `type = "response"` for probabilities. Python's `.predict()` gives **probabilities** by default.
- **Reading `summary()`:** each `Estimate` is log odds → exponentiate. `Pr(>|z|)` = two-sided z test of that one coefficient, holding the others. Full self-esteem model: reading $e^{0.0683} = 1.071$ (7.1% higher odds, p = 0.001); word and math not significant alone, but jointly significant by the $\chi^2$ test (p = 0.032).
---

:::tip What's in the files
- **Handwritten notes** (12 pages): the assumptions, the deviance, the $\chi^2$ tests and calibration.
- **R slides** ("Lecture slides" card): the self-esteem example fitted with `glm`, `predict` and `anova`.
- **Python notebook** ([open it](examples/logistic-regression-python.html)): the same example in statsmodels, same estimates. Each R step below has the Python version next to it.
- The class data set (`selfesteem.csv`, 2,584 people) isn't on the site yet. Every number below is from the professor's printed output; the extra Python marked "not in the notes" was checked on simulated data with the same columns.
:::

## Recap: what the model assumes

**Logistic regression** is a modeling method for **binary** response data, $Y = 1$ or $Y = 0$.

| | assumed true model | estimated from data |
|---|---|---|
| linear regression | $y = \beta_0 + \beta_1 x + \varepsilon$ | $\hat\beta_0, \hat\beta_1$ |
| logistic regression | $P(Y = 1 \mid x) = \dfrac{\exp(\beta_0 + \beta_1 x)}{1 + \exp(\beta_0 + \beta_1 x)}$ | $\hat\beta_0, \hat\beta_1$ |

In linear regression, we assumed there was a true population regression line, which we wanted to estimate from sample data. In logistic regression, we assume $Y$ is a **binary random variable**, and its probability of being 1 varies depending on the value of $x$. Specifically, we assume that dependence has a functional form given by the **logistic function**, for some coefficients $\beta_0, \beta_1$ that we estimate from sample data.

:::def This is an assumption
It is **not** something that is guaranteed.
- Linear regression: the $x$, $y$ association could actually be **nonlinear**, so assuming linearity could be a mistake.
- Logistic regression: the association between $x$ and $P(Y = 1)$ might **not be logistic**. The true relationship might not have the shape we assumed.
:::

## Assumption 1: the logistic shape

If $\beta_1 > 0$, the model assumes that for **larger** values of $x$, the probability of $Y = 1$ is large. As $x$ increases, the prediction increases, approaching 1. As $x$ decreases, the prediction decreases toward 0.

But what if the probability of $Y = 1$ goes up as $x$ increases, and then starts to **decrease** again past a certain point?

- **Income and vote preference:** maybe the probability of preferring the Democratic candidate tends to be lower at higher levels of income, but higher **again** for ultra-wealthy people.
- **Passing a driver's license exam, as a function of age:** lots of teenagers fail, adults pass at a higher rate, but very old people fail at a higher rate again.

[![Left: the only two shapes logistic regression allows, an S-curve that always rises (β₁ > 0) or always falls (β₁ < 0). Middle: P(support Democrat) falls with income and then rises again. Right: P(pass driving test) rises steeply with age, levels off, then falls for very old drivers. The middle and right shapes can't be fit by logistic regression.](img/notes/logistic-shape-assumption.png)](img/notes/logistic-shape-assumption.png)

:::def What logistic regression can't capture
A logistic regression model **can't** accurately describe a relationship where the probability goes **up and down** as a function of $x$. It only allows the probability to:
- **increase** with $x$ (if $\beta_1 > 0$), or
- **decrease** with $x$ (if $\beta_1 < 0$),

strictly, over the whole range of $x$.
:::

### How to check this assumption

Compared to linear regression, this is a bit harder to assess from the data. Plotting $x$ vs. $y$ on a scatterplot is less useful, since all the $y$ values are 0 or 1, but it is an option.
- Check the **fraction** of $Y = 0$ and $Y = 1$ cases for **different $x$ intervals**. Does it go only up (or only down)?
- **Histogram / boxplot of $x$** for $Y = 0$ and $Y = 1$, **separately**.

:::py Checking the shape (not in the notes)
```
# fraction of Y = 1 in each x interval (here: 5 equal-count groups of x)
dat['x_group'] = pd.qcut(dat['reading'], 5, duplicates='drop')
dat.groupby('x_group', observed=True)['highesteem'].mean()

# x separately for Y = 0 and Y = 1
import seaborn as sns
sns.boxplot(data=dat, x='highesteem', y='reading')
```
:::

If the fractions rise and then fall (or the reverse), a single logistic curve in $x$ is the wrong shape. With reading scores 0–15 there are only 16 distinct values, so `qcut` makes uneven groups; `duplicates='drop'` stops it from erroring when several cut points land on the same score.

## Assumption 2: independence

We assume the observations in our data are **independent** of each other. As was the case for linear regression, we usually only worry about this if there is a contextual reason to suspect correlation, e.g. data collected sequentially.

:::def Conditional independence
More precisely: we assume the $Y$ values are independent **given $x$**. For any particular $x$ value, the $y$ values are independent of each other.
:::

| | how independence is stated |
|---|---|
| linear regression | the **error terms** $\varepsilon$ are independent |
| logistic regression | there is **no error term** explicit in the model formulation, so we **don't** frame it as a statement about errors. Each $Y$ is either 1 or 0, randomly, with probability $p$. |

:::example Violation: credit card fraud
$$Y = \begin{cases} 1 & \text{transaction fraudulent} \\ 0 & \text{not} \end{cases}$$
Data: **sequential over time**, transactions for the same person. If two sequential purchases had similar dollar amounts and were in the same ZIP code at similar types of businesses, whether they were fraudulent might **not** be independent. If the card was stolen, the first one being fraudulent means the second one probably is too: sequential transactions are likely **all** fraudulent.
:::

## Other issues (not assumptions, but still problems)

Those are the main assumptions. There are other issues that impact the **quality** of the model, but do not necessarily make logistic regression an invalid choice.

- **Multicollinearity** is still problematic. Highly correlated predictors, or collinearity among 3 or more predictors, makes the model **unstable**.
  - Exact collinearity: can't fit the model.
  - Approximate: large uncertainty about the coefficients (same as [L16](#L16)).
- **$x$ values far away from the rest of the data** ("influence points") still have a disproportionate effect on the fitted model (same as [L12](#L12)).

## Goodness of fit: the deviance

To evaluate the quality of a fitted logistic regression model, we **don't** usually talk about $R^2$ or the sum of squared residuals $\sum_{i=1}^n (y_i - \hat y_i)^2$. We aren't estimating $y$ any more; we're estimating $P(Y = 1)$.

:::def Deviance
A quantity related to the sum of squared residuals. It quantifies how closely the predicted probabilities $\hat p_i$ align with the observed $y$ values (0 or 1): the **disagreement** between the predicted $\hat p$'s and the observed $y$'s.
- **Smaller is better.**
- Think of it as describing how much our model **deviates** from a perfect fit to the observed data.
- We won't calculate it directly by hand. Software computes it: deviance $= -2 \times$ (log-likelihood).
:::

Using the deviance, we can perform hypothesis tests **similar to the F tests** we used for linear regression ([L14](#L14), [L15](#L15)).

:::tip Where the deviance comes from (not in the notes)
For a 0/1 response the formula is $D = -2\sum_{i=1}^n \left[y_i \log \hat p_i + (1 - y_i)\log(1 - \hat p_i)\right]$. Each observation adds a large amount when the model gave a **low** probability to what actually happened ($\hat p_i$ near 0 but $y_i = 1$). A perfect model ($\hat p_i = 1$ whenever $y_i = 1$, 0 otherwise) has $D = 0$. You won't be asked to compute this by hand.
:::

## Test 1: is the model better than the null model?

One test we can do: a test for **any** (logistic) relationship between the predictors and the response. With two predictors:

$$\log\left(\frac{\hat p}{1-\hat p}\right) = \hat\beta_0 + \hat\beta_1 x_1 + \hat\beta_2 x_2$$

$$H_0: \beta_1 = \beta_2 = 0 \qquad H_a: \text{at least one} \ne 0$$

:::def Null model
A model in which **all the slope coefficients are zero**. It predicts the **same probability** for every observation.
:::

We can test whether our model is a significant improvement over the null model: whether using the predictor variables gives better predictions than just predicting the same probability everywhere. Rejecting $H_0$ means including the predictors yields a significant improvement.

:::formula Chi-squared test vs the null model ★
$$\text{test statistic} = \text{null deviance} - \text{model deviance}$$
Compare it to a $\chi^2$ (chi-squared) distribution to get a p-value. Like the $t$ and $F$ distributions, $\chi^2$ has a degrees of freedom parameter:
$$\text{df} = \text{df}_{\text{null}} - \text{df}_{\text{model}} = (n - 1) - (n - p - 1) = p$$
- Logistic regression model df $= n - p - 1$ ($n$ = number of data points, $p$ = number of predictors), just like linear regression. With 2 predictors: $n - 2 - 1 = n - 3$.
- Null model df $= n - 1$ (zero predictors).
- p-value = area to the **right** of the test statistic. **Reject if the p-value is small.**
:::

If including the predictors in the model makes the deviance a lot **smaller**, then we think they probably do have a relationship with $y$ (specifically, in the form assumed by the model).

## Test 2: comparing a full and a reduced model

Like the F tests for linear regression models ([L15](#L15)), we can also compare a **"full"** model and a **"reduced"** model, where the reduced model only uses a subset of the predictors in the full model.

$$\text{full: } \log\left(\frac{p}{1-p}\right) = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \beta_3 x_3$$
$$H_0: \beta_1 = \beta_2 = 0 \qquad H_a: \text{at least one} \ne 0$$
$$\text{reduced: } \log\left(\frac{p}{1-p}\right) = \beta_0 + \beta_3 x_3$$

Similar to the previous test: we fit both models, and compare the deviance values.

:::formula Chi-squared test for nested models ★
$$\text{test statistic} = \text{deviance}_{\text{reduced}} - \text{deviance}_{\text{full}}$$
$$\text{df} = \text{df}_{\text{reduced}} - \text{df}_{\text{full}}$$
In the example above: $\text{df}_{\text{full}} = n - 3 - 1 = n - 4$, $\text{df}_{\text{reduced}} = n - 1 - 1 = n - 2$, so $\text{df}_{\text{reduced}} - \text{df}_{\text{full}} = 2$ (the number of coefficients set to 0 in $H_0$).
:::

If including $x_1$ and $x_2$ reduces the deviance a lot, then we would think at least one of them significantly improves our ability to predict $P(Y = 1)$, **in a model that already includes $x_3$**.

:::tip The deviance can only go down (not in the notes)
Adding predictors never makes the deviance larger, the same way adding predictors never lowers $R^2$. So the test statistic is always $\ge 0$, and the question is only whether the drop is **bigger than chance** would give. Test 1 is just Test 2 with the null model as the reduced model.
:::

## Calibration

We can also assess the model quality by checking **calibration**. If our model estimates that $P(Y = 1 \mid x = 5) = 0.75$, then in the observed data, roughly 75% of the observations with $x = 5$ should have $y = 1$.

:::def Calibrated
For any $x^*$: the estimated $P(Y = 1 \mid x^*)$ should be $\approx$ the observed frequency of $Y = 1$ when $x = x^*$. If the observed frequency **doesn't** match the predicted probability, the predictions are **not calibrated**.
:::

**Example:** if the model says 80% of high school students with parent income of \$30,000 will graduate, but in the data only 60% with that family income do, then something is wrong. The model is not "calibrated."

There are a few complications:
1. The observed frequency **won't perfectly match** the predicted probability, because our sample data is subject to randomness.
2. For many data sets, we **don't have lots of repeated values of $x$**. There might only be one or two families in the sample with each specific income value, so we can't check how often students with family income of \$30k graduated: we only have one observation.

### Buckets of $\hat p$

What we can do instead is split the observations into **buckets** based on their estimated probability. For all data points with predicted probability $\hat p$ between 0.2 and 0.3, what fraction had $y = 1$? It should be between 20% and 30% (roughly; it could differ a bit due to randomness).

:::formula Decile calibration check
1. Sort the $\hat p_i$ and split into 5 or 10 groups with (roughly) **equal numbers** of data points: the bottom 10% of $\hat p_i$ values, the next lowest 10%, etc.
2. For each group, compute the **fraction of data points with $y_i = 1$**.
3. Compare to the group's $\hat p$ range. Calibrated → they roughly match.
:::

There are also more elaborate ways to check/test for calibration, but we won't get into that.

:::py Decile calibration table (not in the notes)
```
dat['p_hat'] = model1_fit.predict()                 # one p-hat per person
dat['bucket'] = pd.qcut(dat['p_hat'], 10, duplicates='drop')
dat.groupby('bucket', observed=True).agg(
    n=('highesteem', 'size'),
    avg_p_hat=('p_hat', 'mean'),
    frac_y1=('highesteem', 'mean'))
```
:::

Read it row by row: `avg_p_hat` and `frac_y1` should be close. In this data, many people share the same reading score and therefore the same $\hat p$, so the 10 buckets come out with unequal counts. That's expected.

## In R: the self-esteem example

$$Y = \begin{cases} 1 & \text{high self-esteem} \\ 0 & \text{otherwise} \end{cases} \qquad X = \text{reading comprehension score}$$

### Fitting the model

The command for fitting a logistic regression model in R is `glm()` (**generalized linear model**). It can fit several different types of models. To get a logistic regression, specify `family = "binomial"`.

:::r Fit and coefficients
```
model1 <- glm(highesteem ~ reading,
              family = "binomial", data = dat)
summary(model1)$coefficients
##               Estimate Std. Error   z value     Pr(>|z|)
## (Intercept) -0.9032334 0.14911054 -6.057475 1.382749e-09
## reading      0.1116425 0.01290807  8.649047 5.193121e-18
```
:::

The output is similar to `lm()`, with **z values** instead of t values. The estimates are on the **log odds** scale ([L19](#L19)): $\log\frac{\hat p}{1-\hat p} = -0.903 + 0.112 \times \text{reading}$, and $e^{0.1116} \approx 1.118$, so one more reading point ↔ about **11.8% higher odds** of high self-esteem.

:::r Fitted probabilities for the data
```
model1$fitted.values[1:5]
##         1         2         3         4         5
## 0.4419188 0.6838247 0.4974768 0.6074193 0.5530971
```
:::

### Making predictions

:::r predict() returns log odds by default
```
predict(model1, newdata = data.frame('reading' = 18))
##        1
## 1.106332
```
:::

What's going on here? This value is **larger than 1**. By default, `predict()` returns $\hat\beta_0 + \hat\beta_1 x$: the **log odds**. Check: $-0.9032 + 0.1116(18) = 1.106$.

:::r type = "response" gives the probability
```
predict(model1, newdata = data.frame('reading' = 18),
        type = "response")
##         1
## 0.7514447
```
:::

We estimate that someone with a reading score of 18 has roughly a **75%** probability of high self-esteem. Check: $\frac{e^{1.106}}{1 + e^{1.106}} = 0.751$.

### Goodness of fit in R

Is this model (using reading score as a predictor) better than the null model (predicting the same probability for every reading score)?

:::r anova(model, test = "Chisq")
```
anova(model1, test = "Chisq")
## Analysis of Deviance Table
## Model: binomial, link: logit
## Response: highesteem
## Terms added sequentially (first to last)
##
##         Df Deviance Resid. Df Resid. Dev Pr(>Chi)
## NULL                     2583     3508.3
## reading 1    77.244      2582     3431.0 < 2.2e-16 ***
```
:::

| row | Resid. Df | Resid. Dev |
|---|---|---|
| NULL (null model) | $n - 1 = 2583$ | null deviance 3508.3 |
| reading | $n - 1 - 1 = 2582$ | model deviance 3431.0 |

Test statistic $= 3508.3 - 3431.0 = 77.244$ (the `Deviance` column), df = 1. Small p-value → reject $H_0$, conclude reading scores **are** useful for predicting self-esteem.

### Calibration in R

There are only a few different reading score values in the data, each with multiple observations, so here we **can** check calibration at each $x$:

```
table(dat$reading)
##   0   1   2   3   4   5   6   7   8   9  10  11  12  13  14  15
##   6   7  20  28  62  86  77  93  97 146 187 275 360 474 433 233
```

Does the predicted probability of high self-esteem for people with reading score 10 match the observed fraction?

:::r Predicted vs observed at reading = 10
```
predict(model1, newdata = data.frame('reading' = 10),
        type = 'response')
##         1
## 0.5530971
mean(dat$highesteem[dat$reading == 10])
## [1] 0.5721925      # value from the Python notebook; the slide leaves it blank
```
:::

Predicted ≈ 55%, observed ≈ 57% (187 people with reading = 10): fairly close. We could check this for each reading score, although there are very few observations with reading score below 4.

### Comparing nested models in R

Add more predictors: $X_1$ = reading comprehension, $X_2$ = word recognition, $X_3$ = arithmetic reasoning.

:::r Full model
```
fullmodel <- glm(highesteem ~ reading + word + math,
                 data = dat, family = "binomial")
summary(fullmodel)
##               Estimate Std. Error z value Pr(>|z|)
## (Intercept) -1.040702    0.163602  -6.361    2e-10 ***
## reading      0.068319    0.020943   3.262  0.00111 **
## word         0.016686    0.009729   1.715  0.08632 .
## math         0.009752    0.008183   1.192  0.23339
##     Null deviance: 3508.3  on 2583  degrees of freedom
## Residual deviance: 3424.1  on 2580  degrees of freedom
## AIC: 3432.1
```
:::

The summary already prints both deviances: **Null deviance** (null model) and **Residual deviance** (this model), with their df. Residual df $= n - p - 1 = 2584 - 3 - 1 = 2580$.

### Practice: interpreting every row of this summary (not in the notes)

The professor fit this model but didn't interpret its coefficients. This is the kind of output an exam can hand you, so here is each row in her [L19](#L19) wording. Exponentiate first; every estimate is on the **log odds** scale.

| row | $\hat\beta$ | $e^{\hat\beta}$ | interpretation |
|---|---|---|---|
| (Intercept) | $-1.0407$ | — | $\frac{e^{-1.0407}}{1 + e^{-1.0407}} \approx 0.261$: predicted **26%** probability of high self-esteem for someone with reading = word = math = 0 (an extrapolation if no one scores 0 on all three) |
| reading | $0.0683$ | $1.0707$ | among people with the **same word and math scores**, a person with 1 more reading point has odds of high self-esteem about **1.071 times** as large: about **7.1% higher odds** |
| word | $0.0167$ | $1.0168$ | among people with the same reading and math scores, 1 more word-recognition point → about **1.7% higher odds** |
| math | $0.0098$ | $1.0098$ | among people with the same reading and word scores, 1 more arithmetic point → about **1.0% higher odds** |

:::tip Reading's coefficient shrank: why? (not in the notes)
Alone (model1), reading had $\hat\beta = 0.1116$ (11.8% higher odds per point). With word and math in the model it's $0.0683$ (7.1%). The three test scores are correlated, so part of what reading "explained" alone is now credited to word and math. Same idea as adding predictors in [L15](#L15): a coefficient's meaning depends on what else is held constant.
:::

:::def Which p-value, and one- or two-sided?
- The row's `Pr(>|z|)` tests $H_0: \beta_k = 0$ vs $H_a: \beta_k \ne 0$, **two-sided**, holding the other predictors in the model. It's a **z** test, not a t test, so there are no df.
- **reading:** $z = 3.262$, $p = 0.00111 < 0.05$ → reject; reading is useful **in a model that already has word and math**.
- **word:** $p = 0.0863 > 0.05$ → fail to reject at α = 0.05 (two-sided).
- **One-sided** $H_a: \beta_{\text{word}} > 0$: the estimate is positive, matching $H_a$, so halve it: $0.0863/2 = 0.043 < 0.05$ → reject. Halve **only** when the sign of $\hat\beta$ agrees with $H_a$; otherwise the one-sided p-value is $1 - p/2$.
- To test **several** coefficients at once (word **and** math), don't combine z tests. Use the deviance $\chi^2$ test below.
:::

Is this model a significant improvement over the original model (only the reading score)? $H_0: \beta_2 = \beta_3 = 0$.

:::r anova(reduced, full, test = "Chisq")
```
anova(model1, fullmodel, test = "Chisq")
## Model 1: highesteem ~ reading
## Model 2: highesteem ~ reading + word + math
##   Resid. Df Resid. Dev Df Deviance Pr(>Chi)
## 1      2582     3431.0
## 2      2580     3424.1  2   6.8978  0.03178 *
```
:::

[![Two chi-squared densities. Left: df = 1, the test statistic 77.24 is so far in the right tail that the shaded area (p = 1.5e-18) is invisible. Right: df = 2, test statistic 6.90 with a small shaded right tail of area 0.0318.](img/notes/logistic-chisq-tests.png)](img/notes/logistic-chisq-tests.png)

Test statistic $= 3431.0 - 3424.1 = 6.8978$, df $= 2582 - 2580 = 2$, p $= 0.032 < 0.05$ → reject $H_0$. Either word recognition scores, arithmetic reasoning scores, **or both**, significantly improve our ability to predict high self-esteem, **in a model that also accounts for reading comprehension**.

:::tip Individual z tests vs the joint test (not in the notes)
In the full model, neither `word` (p = 0.086) nor `math` (p = 0.233) is significant **on its own**, yet together they are (p = 0.032). Same lesson as the F test in [L15](#L15): the joint test asks a different question than the one-at-a-time tests, so a pair can matter even when neither $z$ test rejects. The test doesn't tell you **which** one helps.
:::

## In Python: the same example

The [Python notebook](examples/logistic-regression-python.html) uses `statsmodels.formula.api` imported as `sm`, the same way as the OLS notebooks.

:::py Fit
```
import numpy as np
import pandas as pd
import statsmodels.formula.api as sm
from scipy import stats

dat = pd.read_csv('selfesteem.csv')
model1 = sm.logit('highesteem ~ reading', data=dat)
model1_fit = model1.fit()
# Optimization terminated successfully.
#          Current function value: 0.663897
#          Iterations 4
model1_fit.params
# Intercept   -0.903233
# reading      0.111643
```
:::

`sm.logit` replaces R's `glm(..., family = "binomial")`. The "Optimization terminated successfully" message is normal: there's no formula for $\hat\beta$ like least squares, so the computer searches for the values that maximize the likelihood (**MLE** in the summary). `model1_fit.summary()` gives the same table as R: coef $-0.9032$ and $0.1116$, std err 0.149 and 0.013, z $-6.057$ and $8.649$.

:::py Predictions: probabilities by default
```
model1_fit.predict(pd.DataFrame({'reading': [10, 18]}))
# 0    0.553097
# 1    0.751445
model1_fit.predict()          # one p-hat for every row of dat
# array([0.44191885, 0.68382469, 0.49747676, ..., 0.63369923, 0.49747676, 0.63369923])
```
:::

**Unlike R**, Python's `predict` returns the estimated **probability** by default. If you ever want the log odds in Python, use `model1_fit.predict(new, which='linear')` (not in the notes).

:::py Calibration at reading = 10
```
np.mean(dat.loc[dat['reading'] == 10, 'highesteem'])   # observed fraction
# 0.5721925133689839
model1_fit.predict(pd.DataFrame({'reading': [10]}))      # estimated probability
# 0    0.553097
```
:::

:::py Deviance test vs the null model
```
nullmodel = sm.logit('highesteem~1', data=dat)
null_deviance = -2*nullmodel.loglike(nullmodel.fit().params)
print(null_deviance)                     # 3508.2649549451876
model1_deviance = -2*model1.loglike(model1_fit.params)
print(model1_deviance)                   # 3431.0205818575946
deviance_diff = null_deviance - model1_deviance   # 77.244
df_diff = 1
1 - stats.chi2.cdf(x = deviance_diff, df = df_diff)
# 0.0
```
:::

Python has no `anova` for logit models, so we build the test by hand: **deviance = −2 × log-likelihood**. `highesteem~1` is the **null model** (intercept only). `model.loglike(params)` evaluates the log-likelihood at the fitted coefficients.

:::tip The p-value isn't really 0 (not in the notes)
`1 - stats.chi2.cdf(...)` prints `0.0` because the true p-value, $1.5 \times 10^{-18}$, is smaller than the rounding error of subtracting from 1. Report it as "p < 0.001" (R prints `< 2.2e-16`). `stats.chi2.sf(deviance_diff, df_diff)` (the "survival function," $1 -$ cdf computed directly) gives `1.51e-18`. That's the same number as **LLR p-value: 1.511e-18** in the summary: the summary's `LLR p-value` **is** this test against the null model, and `model1_fit.llr` is the deviance difference.
:::

:::py Nested model test
```
full_model = sm.logit('highesteem ~ reading + word + math', data = dat)
full_model_fit = full_model.fit()
fullmodel_deviance = -2*full_model.loglike(full_model_fit.params)
deviance_diff = model1_deviance - fullmodel_deviance   # reduced - full = 6.898
df_diff = 2
1-stats.chi2.cdf(x=deviance_diff, df=df_diff)
# 0.031780947281125904
```
:::

Same test, same p-value (0.0318) as R's `anova(model1, fullmodel, test = "Chisq")`. Order matters: **reduced minus full**, so the difference is positive.

:::tip Reading the statsmodels summary (not in the notes)
| summary line | meaning |
|---|---|
| `Df Residuals: 2582` | $n - p - 1$ |
| `Df Model: 1` | $p$, number of predictors |
| `Log-Likelihood: -1715.5` | deviance $= -2(-1715.5) = 3431.0$ |
| `LL-Null: -1754.1` | null deviance $= 3508.2$ |
| `LLR p-value: 1.511e-18` | χ² test vs the null model |
| `Pseudo R-squ.: 0.02202` | $1 - \text{LL}/\text{LL-Null}$. Not the same as $R^2$; the notes say we don't use $R^2$ here. |
| `z`, `P>|z|` | test of one coefficient = 0, like R's z value |

"Current function value: 0.663897" is the **average** negative log-likelihood per observation: $2 \times 2584 \times 0.663897 = 3431.0$, the deviance again.
:::

## R vs Python cheat sheet

| task | R | Python (statsmodels) |
|---|---|---|
| fit | `glm(y ~ x, family = "binomial", data = dat)` | `sm.logit('y ~ x', data=dat).fit()` |
| coefficients | `summary(m)$coefficients` | `m_fit.params`, `m_fit.summary()` |
| fitted $\hat p$ | `m$fitted.values` | `m_fit.predict()` |
| new $\hat p$ | `predict(m, newdata, type = "response")` | `m_fit.predict(new_df)` |
| new log odds | `predict(m, newdata)` (default) | `m_fit.predict(new_df, which='linear')` |
| deviance | `deviance(m)`, or in `summary` | `-2*m.loglike(m_fit.params)` or `-2*m_fit.llf` |
| null model | `glm(y ~ 1, ...)` | `sm.logit('y~1', data=dat)` |
| test vs null | `anova(m, test = "Chisq")` | `stats.chi2.sf(null_dev - dev, p)` |
| nested test | `anova(reduced, full, test = "Chisq")` | `stats.chi2.sf(dev_red - dev_full, df_diff)` |

## Remember for the test

:::tip On the exam
1. **Shape assumption:** logistic regression forces $P(Y = 1 \mid x)$ to only rise ($\beta_1 > 0$) or only fall ($\beta_1 < 0$). Up-then-down (driving test vs age) → logistic regression can't fit it.
2. **Check the shape** with fractions of $Y = 1$ across $x$ intervals, or boxplots/histograms of $x$ split by $Y$.
3. **Independence** is about the $Y$'s **given $x$**, not error terms (there is no $\varepsilon$). Sequential data on the same person (fraud) is the classic violation.
4. Collinearity and influential points are **issues**, not assumptions: they hurt the model without making logistic regression invalid.
5. **No $R^2$.** Use the **deviance**; smaller = better fit.
6. **Test vs null:** null deviance − model deviance, $\chi^2$ with df = number of predictors.
7. **Nested test:** deviance(reduced) − deviance(full), $\chi^2$ with df = df(reduced) − df(full) = number of extra predictors. Conclusion: "at least one of [extra predictors] improves prediction of [Y], **in a model that already includes** [other predictors]."
8. **Calibration:** $\hat p \approx$ observed fraction of $Y = 1$. Few repeated $x$ values → bucket $\hat p$ into deciles.
9. **R `predict()` gives log odds** unless `type = "response"`. **Python `.predict()` gives probabilities.**
10. Python's `1 - stats.chi2.cdf(...)` can print 0.0. Write "p < 0.001," never "p = 0."
11. **`summary()` rows:** `Estimate` is on the log odds scale, so exponentiate before interpreting. `Pr(>|z|)` is a **two-sided** z test of one coefficient, holding the others. Halve it for a one-sided test only if the estimate's sign matches $H_a$.
:::
