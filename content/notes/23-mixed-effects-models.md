---
id: L23
date: 2026-12-09
title: Mixed effects models: grouped data, random effects and repeated measures
pdf: notes/2026-12-09-mixed-effects-models.pdf
part: Part II
topics: mixed effects models, random effects, fixed effects, grouped data, clustered data, correlated errors within groups, test scores, schools, hospitals, within-group correlation, generalized least squares, GLS, school as categorical predictor, per-group offset, alpha_j, sum-to-zero constraint, baseline category, average regression line, geography vs school, random sample of groups, variance of offsets, random intercepts, random slopes, c_j, repeated measures, chick weights, diet, AR(1) within subject
summary: Correlated errors don't only come from **time**. In **grouped** data (students in schools, patients in hospitals), $y$ values in the same group can be **more alike than $x$ explains**, so residuals are correlated **within** a group: $\text{corr}(\varepsilon_{ij}, \varepsilon_{kj}) = \rho$, but 0 across groups. Two fixes: **GLS** with that correlation structure, or a **per-group offset** $y_{ij} = \beta_0 + \alpha_j + \beta_1 x_{ij} + \varepsilon_{ij}$ with $\frac1J\sum \alpha_j = 0$, so $\beta_0 + \beta_1 x$ is the **average** line across schools. Because the schools are a **random sample**, the $\alpha_j$ are **random effects**; what's interesting is their **variability**, not each value. $\beta_1$ is shared by every group, a **fixed effect**. A model with both is a **mixed effects model**. Extensions: **random slopes** $(\beta_1 + c_j)x_{ij}$ with $\sum c_j = 0$, and **repeated measures** (each chick is its own group, optionally with AR(1) errors within each chick).
takeaways:
- **Recap (L22):** AR(1) errors $\varepsilon_t = \rho\,\varepsilon_{t-1} + w_t$, fit with **GLS**; forecast the next point with $\hat y_{T+1} = \hat\beta_0 + \hat\beta_1 x_{T+1} + \hat\rho\,\hat e_T$.
- **Grouped data:** students @ schools, patients @ hospitals. If $y$ values **within a group** are more similar than $x$ explains, errors are correlated **within groups** (instead of across time).
- **Picture:** same income, but school A's scores mostly above the line (positive residuals), school B's mostly below (negative). Residuals look like their own school's, not the other school's.
- **Correlation structure:** $\text{corr}(\varepsilon_{ij}, \varepsilon_{kj}) = \rho$ for two students at the **same** school; $\text{corr}(\varepsilon_{ij}, \varepsilon_{k\ell}) = 0$ for **different** schools ($j \ne \ell$).
- **Option 1:** GLS with this structure (GLS works for more than AR(1)).
- **Option 2:** school as a categorical predictor, $y_{ij} = \beta_0 + \alpha_j + \beta_1 x_{ij} + \varepsilon_{ij}$, one offset $\alpha_j$ per school, constrained so $\frac1J\sum_{j=1}^J \alpha_j = 0$ (instead of a baseline category).
- **Average line:** with the constraint, $E(\text{score} \mid x) = \beta_0 + \beta_1 x$ is the line for an arbitrary student, school unknown.
- **Geography vs school:** geography (urban/suburban/rural) has **all levels** in the data and each coefficient is interesting → ordinary categorical predictor. School is a **random sample** of schools; each $\alpha_j$ isn't interesting, their **variability** is (small → schools similar; large → big differences after accounting for SES).
- **Random effects** = per-group terms ($\alpha_j$). **Fixed effects** = shared across groups ($\beta_1$). Both → **mixed effects model**.
- **Random slopes:** $y_{ij} = \beta_0 + \alpha_j + (\beta_1 + c_j)x_{ij} + \varepsilon_{ij}$ with $\frac1J\sum c_j = 0$: average slope $\beta_1$, but the income–score association can differ by school.
- **Repeated measures:** same subjects measured over time (chick weights). Each chick is its own group: $y_{jt} = \beta_0 + \alpha_j + \beta_1\,\text{diet}_j + \beta_2\,\text{time} + \varepsilon_{jt}$; can also assume AR(1) errors within each chick.
---

:::tip What's in the files
- **Handwritten notes** (15 pages): pages 1–5 recap [L22](#L22) (serial correlation, AR(1) errors, GLS, forecasting). **The new material starts on page 6** and is the focus of this page.
- No R code was handed out for this lecture. The R boxes below are marked **not in the notes**: they show how these models are usually fit, so you can recognize the output if it comes up.
:::

## Recap: correlated errors over time

The first five pages review [L22](#L22):

- $y_t = \beta_0 + \beta_1 x_t + \varepsilon_t$ with **correlated** errors. Data collected sequentially can be more similar over time than the linear model captures → **serial correlation**: consecutive residuals tend to have the **same sign**.
- **Check:** fit OLS, then plot residuals in order (clusters of all-positive / all-negative), residuals vs **lagged** residuals (non-symmetric shape), and the (partial) autocorrelations.
- **AR(1) errors** are often adequate: $\varepsilon_t = \rho\,\varepsilon_{t-1} + w_t$, $w_t \overset{iid}{\sim} N(0, \sigma^2)$, $-1 \le \rho \le 1$, and still $E(\varepsilon_t) = 0$.
- Estimate $\hat\beta_0, \hat\beta_1$ by **generalized least squares**: replace $\sum (y_i - (\hat\beta_0 + \hat\beta_1 x_i))^2$ with a similar function that includes $\rho$.
- **Fitted values** are still points on the line, $\hat y_i = \hat\beta_0 + \hat\beta_1 x_i$, and so is the prediction for an **arbitrary** time with $x = x^*$.
- **Forecasting the next point:** $\hat y_{T+1} = \hat\beta_0 + \hat\beta_1 x_{T+1} + \hat\rho\,\hat e_T$. If the last point was above the line and $\hat\rho > 0$, we predict the next one is above too.

**Today:** the same problem (errors not independent), but the correlation comes from **groups** instead of time.

## Correlated errors in grouped data

Correlated error terms can also arise when the data have some kind of **grouped structure**:

- test scores for students at different **schools**
- health outcomes for patients at different **hospitals**

:::def When grouping causes correlated errors
If the response values tend to be **more similar within a group than is explained by $x$ alone**, the error terms in the linear model can be correlated.
:::

### The test score example

We have scores on the same standardized test for students from a **sample of schools**, with several students per school.

:::def Notation
- $y_{ij}$: standardized test score for **student $i$ at school $j$**, $j = 1, 2, \dots, J$
- $x_{ij}$: family income (socioeconomic status) for student $i$ at school $j$
$$y_{ij} = \beta_0 + \beta_1 x_{ij} + \varepsilon_{ij}$$
:::

Suppose that for two schools, A and B, **among students with the same family income**, students at school A tend to score higher than students at school B.

Fit one line to the whole data set ($Y$ = test score, $X$ = SES):
- **School A:** scores mostly **higher** than the model predicts → mostly **positive** residuals
- **School B:** scores mostly **lower** → mostly **negative** residuals

:::example What the residuals look like
- School A: $(+1, +5, +2, 0, +3)$, similar to each other
- School B: $(-2, -0.5, -3, 0, -1)$, similar to each other
- A and B: **not** similar

The residuals are **correlated within each school**. So we'd expect the same for the (unknown) error terms in the true population model.
:::

:::formula Within-group correlation structure ★
$$\text{corr}(\varepsilon_{ij}, \varepsilon_{kj}) = \rho \qquad \text{two students } i, k \text{ at the same school } j$$
$$\text{corr}(\varepsilon_{ij}, \varepsilon_{k\ell}) = 0 \qquad \text{students at different schools } (j \ne \ell)$$
Errors are correlated **within school**, instead of **across time**.
:::

:::tip Compare with AR(1) (not in the notes)
In AR(1), how correlated two errors are depends on **how far apart in time** they are ($\rho$, $\rho^2$, $\rho^3$, …). Here there's no ordering: **any two students at the same school** have the same correlation $\rho$, and students at different schools have none. This pattern is often called "compound symmetry" or "exchangeable" correlation.
:::

## Two ways to handle it

### Option 1: generalized least squares

GLS works for **more than just AR(1) errors**. If we think this within-school structure exists, GLS can assume it instead of AR(1).

:::r GLS with within-school correlation (not in the notes)
```
library(nlme)
gls_model <- gls(score ~ income, data = dat,
                 corr = corCompSymm(form = ~ 1 | school))
```
:::

- Same idea as `corAR1` in [L22](#L22), different structure: `corCompSymm` = one shared correlation for every pair **in the same group**.
- `~ 1 | school` says "the groups are defined by the `school` column." Row order doesn't matter here, unlike `corAR1(form = ~1)`.

### Option 2: school as a categorical predictor (a per-group offset)

Include the school ID in the model directly:

:::formula Model with a school offset ★
$$y_{ij} = \beta_0 + \alpha_j + \beta_1 x_{ij} + \varepsilon_{ij}$$
- $\alpha_j$: **offset for school $j$** (each school has one). It lets some schools be slightly higher or lower on average than others.
- **Modeling choice:** the offsets are zero on average across schools,
$$\frac{1}{J}\sum_{j=1}^{J} \alpha_j = 0$$
:::

**How this differs from our usual categorical predictors** ([L17](#L17)): there, we chose one category as the **baseline** and left out its indicator. Here it's like there's an indicator for **every** school (no baseline), but the coefficients are **constrained to sum to zero**. (You aren't responsible for this, but we have to do one of the two things to avoid **redundancy** in the linear model.)

:::tip Why one of the two is needed (not in the notes, not required)
Every student is at exactly one school, so the school indicators always add up to 1, the same as the intercept column. With an intercept **and** all $J$ indicators, you could add 5 to $\beta_0$ and subtract 5 from every $\alpha_j$ and get identical predictions. Dropping a baseline or forcing $\sum\alpha_j = 0$ picks one answer.
:::

:::formula The average regression line ★
With the sum-to-zero constraint, the "average" line across schools is $\beta_0 + \beta_1 x_{ij}$. For an **arbitrary student** whose school we don't know:
$$E(\text{test score} \mid x) = \beta_0 + \beta_1 x, \qquad \hat y = \hat\beta_0 + \hat\beta_1 x$$
For a student at school $j$, the line shifts by $\alpha_j$: $\beta_0 + \alpha_j + \beta_1 x$.
:::

## Geography vs school: fixed vs random

We could also have a categorical predictor for **geographic region** (urban, suburban, rural):
$$y_{ij} = \beta_0 + \beta_1\,\text{urban} + \beta_2\,\text{suburban} + \beta_3\,\text{SES} + \varepsilon_{ij}$$

Both "geography" and "school" are categorical. Based on the context, we still treat them differently:

| | Geography | School |
|---|---|---|
| Levels in the data | **All** possible levels (3 types, all observed) | A **random sample** of schools, not every school |
| What's interesting | The **coefficient for each level**: average scores for urban, suburban and rural students | **Not** each $\alpha_j$. The **variability** of $\alpha_1, \dots, \alpha_J$ |

"How much do test scores at Andover High School differ from the overall HS student population?" is often **not** the question we want to answer. What's usually more interesting is the **variance of the per-school offsets**: how much variability there is in average test scores across schools **after accounting for socioeconomic status**.

- **Small** variability: average test scores don't differ much across schools.
- **Large** variability: big differences between schools.

:::tip How the variability is written formally (not in the notes)
A random effects model usually assumes the offsets are drawn from a distribution: $\alpha_j \overset{iid}{\sim} N(0, \sigma_\alpha^2)$, independent of the $\varepsilon_{ij}$. Then "the variability of the offsets" is $\sigma_\alpha^2$, one number about the whole population of schools. The mean 0 plays the role of the sum-to-zero constraint. This is also exactly what creates the within-school correlation: two students at school $j$ share the same $\alpha_j$, so $\rho = \sigma_\alpha^2 / (\sigma_\alpha^2 + \sigma^2)$.
:::

## Random effects, fixed effects and mixed effects

:::def Random vs fixed effects ★
$$y_{ij} = \beta_0 + \underbrace{\alpha_j}_{\text{random effect}} + \underbrace{\beta_1 x_{ij}}_{\text{fixed effect}} + \varepsilon_{ij}$$
- **Random effects:** the per-group offsets $\alpha_j$. They correspond to the **random sample** of schools in the data set (named like "interaction effect" for an interaction coefficient).
- **Fixed effect:** the SES coefficient $\beta_1$. One single coefficient, the **same regardless of which group (school)** the data point belongs to; shared across groups.
:::

:::def Mixed effects model ★
Before today, every model had only **fixed effects**. A model that has **random and fixed effects** is a **mixed effects model**.
:::

### Random slopes

The model above has an additive offset for each school: effectively, **each school has a different intercept**. We can also let **each school have a different slope**:

:::formula Random intercepts and random slopes ★
$$y_{ij} = \beta_0 + \alpha_j + \beta_1 x_{ij} + c_j x_{ij} + \varepsilon_{ij} = (\beta_0 + \alpha_j) + (\beta_1 + c_j)\,x_{ij} + \varepsilon_{ij}$$
- $c_j$: offset to the **slope** for school $j$, $j = 1, \dots, J$. School $j$'s slope is $\beta_1 + c_j$.
- **Modeling choice (again):** $\frac{1}{J}\sum_{j=1}^J c_j = 0$, so the **average slope across schools is $\beta_1$**.
:::

**Interpretation:** at school $j$, the estimated difference in test scores between students whose family incomes differ by one unit is $\beta_1 + c_j$. On average it's $\beta_1$, but the association between income and test score **can vary across schools**.

:::tip Connection to interactions (not in the notes)
$c_j x_{ij}$ is a school × income **interaction** ([L18](#L18)): the slope on income depends on the school. The difference is the same as before: we treat the $c_j$ as a random sample of slope offsets and care about how much slopes vary, not each school's value.
:::

:::r Fitting mixed effects models in R (not in the notes)
```
library(lme4)
# random intercept for each school
m1 <- lmer(score ~ income + (1 | school), data = dat)
# random intercept and random slope on income for each school
m2 <- lmer(score ~ income + (1 + income | school), data = dat)
summary(m1)
```
:::

- `(1 | school)`: a random **intercept** $\alpha_j$ for each school. `income` outside the parentheses is the **fixed** slope $\beta_1$.
- `(1 + income | school)`: random intercept **and** random slope $c_j$.
- In `summary()`, the **Random effects** table gives the variance of the school offsets (the "variability" the notes care about) and the residual variance; the **Fixed effects** table gives $\hat\beta_0, \hat\beta_1$ like `lm`.
- `nlme::lme(score ~ income, random = ~ 1 | school, data = dat)` fits the same random-intercept model.

## Repeated measures

Mixed effects models are also useful when the data have a **repeated measures** structure: measurements of the same variables, **for the same subjects, over time**.

:::example Chick weights
Studying animal nutrition: give different diets to baby chickens and measure each chick's body weight at several points in time as it grows.
- $y_{jt}$: weight of chick $j$ at time $t$, $j = 1, \dots, J$, $t = 1, \dots, T$

Fixed effects only:
$$y_{jt} = \beta_0 + \beta_1\,\text{diet}_j + \beta_2\,\text{time} + \varepsilon_{jt}$$
But each chick might be **more similar to itself over time** than to other chicks on the same diet.
:::

So **treat each chick as its own group**, like the schools:

:::formula Repeated measures model ★
$$y_{jt} = \beta_0 + \alpha_j + \beta_1\,\text{diet}_j + \beta_2\,\text{time} + \varepsilon_{jt}$$
$\alpha_j$: offset for chick $j$ (random effect). Diet and time: fixed effects.
:::

There are various modifications for a more detailed model. One option: assume the error terms **for each individual chick** are **serially correlated**, e.g. AR(1) errors within each chick, so $(\varepsilon_{j1}, \varepsilon_{j2}, \dots, \varepsilon_{jT})$ are sequentially correlated. This combines today's grouping with [L22](#L22)'s time correlation.

R's built-in `ChickWeight` data set is this exact example (columns `weight`, `Time`, `Chick`, `Diet`).

:::r Random intercept per chick with AR(1) errors (not in the notes)
```
library(nlme)
lme(weight ~ Diet + Time, random = ~ 1 | Chick,
    correlation = corAR1(form = ~ Time | Chick), data = ChickWeight)
```
:::

- `random = ~ 1 | Chick`: an offset $\alpha_j$ for each chick.
- `form = ~ Time | Chick`: order by `Time`, and only errors **within the same chick** are correlated.

## Remember for the test

:::tip On the exam
1. Correlated errors come from **time** (L22) **or groups**: students @ schools, patients @ hospitals. The signal: $y$'s **within a group** are more alike than $x$ alone explains.
2. **Residual pattern:** one group's residuals mostly positive, another's mostly negative. Residuals resemble their own group's, not other groups'.
3. **Structure:** $\text{corr}(\varepsilon_{ij}, \varepsilon_{kj}) = \rho$ (same school), $\text{corr}(\varepsilon_{ij}, \varepsilon_{k\ell}) = 0$ ($j \ne \ell$). Correlated within school, not across time.
4. **Fix 1:** GLS with that structure (GLS isn't only for AR(1)). **Fix 2:** a per-school offset, $y_{ij} = \beta_0 + \alpha_j + \beta_1 x_{ij} + \varepsilon_{ij}$.
5. **Sum-to-zero:** $\frac1J\sum\alpha_j = 0$, an indicator for **every** school with no baseline (instead of the usual baseline approach). Needed to avoid redundancy (details not required).
6. **Average line:** $\beta_0 + \beta_1 x$ = expected score for an arbitrary student, school unknown.
7. **Geography vs school:** all levels observed + each coefficient interesting → fixed categorical predictor. Random **sample** of groups + only their **variability** is interesting → random effect. Small variability = schools similar; large = big differences, after accounting for SES.
8. **Random effects** = per-group ($\alpha_j$). **Fixed effects** = shared across groups ($\beta_1$). Both → **mixed effects model**.
9. **Random slopes:** $(\beta_1 + c_j)x_{ij}$, $\frac1J\sum c_j = 0$. Slope at school $j$ is $\beta_1 + c_j$; **average slope $\beta_1$**; the income–score association can vary by school.
10. **Repeated measures:** same subjects over time (chick weights). Each subject is its own group, $y_{jt} = \beta_0 + \alpha_j + \beta_1\,\text{diet}_j + \beta_2\,\text{time} + \varepsilon_{jt}$; can add AR(1) errors within each subject.
:::
