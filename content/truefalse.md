Every true/false idea from the Exam 1 practice questions (marked **PE #**), plus the other ways the same idea could be worded. Press **Quiz me** to hide the answers, then tap a card to check it. Yellow cards came straight from the practice exam.

:::tip How to attack true/false
- **Absolute words** ("always," "never," "proves," "guarantees," "any") are usually the trap. Ask whether there's a single exception.
- **Population vs. sample:** hypotheses and "true" values use $\beta_1$, $\mu$, $p$. Estimates use $\hat\beta_1$, $\bar x$, $\hat p$.
- **Probability wording on a CI** ("95% probability μ is in…") is always false.
- **Association ≠ causation** unless x was randomly assigned.
- **"Fail to reject" ≠ "accept."**
:::

## Regression model and the fitted line

<ul class="tf">
<li class="pe"><b class="t">TRUE</b> <span>In SLR, the expected value of Y when X = x* is $\beta_0 + \beta_1 x^*$. <i>(PE #1)</i></span><em>The population line is the average of Y at each x; the errors average to 0.</em></li>
<li><b class="f">FALSE</b> <span>Every individual Y value equals $\beta_0 + \beta_1 x$.</span><em>Individuals scatter around the line by $\varepsilon$; only the average sits on it.</em></li>
<li class="pe"><b class="t">TRUE</b> <span>If the data are a random sample and the SLR model is true, $\hat\beta_1$ is unbiased for $\beta_1$. <i>(PE #3)</i></span><em>$E(\hat\beta_1) = \beta_1$: no systematic tendency to be too high or too low.</em></li>
<li><b class="f">FALSE</b> <span>Unbiased means $\hat\beta_1 = \beta_1$ in every sample.</span><em>Each sample's estimate is off; they're right <b>on average</b> over many samples.</em></li>
<li><b class="t">TRUE</b> <span>The least squares line always passes through $(\bar x, \bar y)$.</span><em>$\hat\beta_0 = \bar y - \hat\beta_1\bar x$, so $\hat y(\bar x) = \bar y$.</em></li>
<li class="pe"><b class="f">FALSE</b> <span>To check $E(\varepsilon) = 0$, compute the mean residual; if it's not near 0, the assumptions are violated. <i>(PE #6)</i></span><em>Least squares residuals (with an intercept) <b>always</b> average exactly 0, so this check can't detect anything.</em></li>
<li class="pe"><b class="f">FALSE</b> <span>Linear regression gives reliable predictions for x values beyond the observed range. <i>(PE #8)</i></span><em>That's extrapolation: no evidence the line continues outside the data.</em></li>
<li><b class="f">FALSE</b> <span>A steeper fitted slope means it is estimated more precisely.</span><em>Precision depends on $\text{var}(\hat\beta_1) = \sigma^2/[(n-1)S_x^2]$: less scatter, more points, more spread in x.</em></li>
<li><b class="f">FALSE</b> <span>Regressing X on Y gives slope $1/\hat\beta_1$.</span><em>The reversed slope is $r^2/\hat\beta_1$, smaller unless the points lie exactly on a line.</em></li>
<li><b class="f">FALSE</b> <span>The intercept is always meaningful.</span><em>Only if x = 0 is possible and inside the observed range.</em></li>
</ul>

## Correlation, R² and sums of squares

<ul class="tf">
<li class="pe"><b class="f">FALSE</b> <span>The correlation depends on which variable is labeled X and which is Y. <i>(PE #2)</i></span><em>$r_{xy} = r_{yx}$: the formula is symmetric. (The <b>slope</b> is not.)</em></li>
<li><b class="t">TRUE</b> <span>Changing units (inches to cm, °F to °C) doesn't change r.</span><em>Correlation has no units. A positive rescaling leaves it unchanged.</em></li>
<li class="pe"><b class="t">TRUE</b> <span>For any fitted SLR, $\sum (y_i - \hat y_i)^2 \le \sum (y_i - \bar y)^2$. <i>(PE #5)</i></span><em>The flat line $\hat y = \bar y$ is one possible line, and least squares picks the best one, so SSE ≤ SST and $0 \le R^2 \le 1$.</em></li>
<li><b class="t">TRUE</b> <span>In simple linear regression, $R^2 = r^2$.</span><em>Both measure the strength of the <b>linear</b> relationship.</em></li>
<li><b class="f">FALSE</b> <span>$R^2 \approx 0$ means X and Y are unrelated.</span><em>The relationship could be strong but curved (salmonella, HW 5).</em></li>
<li><b class="f">FALSE</b> <span>A significant slope or a high $R^2$ shows that X causes Y.</span><em>Observational data show association only. Causation needs random assignment.</em></li>
<li><b class="f">FALSE</b> <span>If $\text{cor}(X,Y) = 0$, X and Y are independent.</span><em>Independent ⇒ cov = 0, but not the reverse: a U-shape can have r = 0.</em></li>
<li><b class="t">TRUE</b> <span>If X and Y are independent, $\text{cov}(X,Y) = 0$.</span><em>That's why variances simply add for independent variables.</em></li>
</ul>

## Hypothesis tests and p-values

<ul class="tf">
<li class="pe"><b class="f">FALSE</b> <span>If a test fails to reject $H_0: \beta_1 = 0$, there is no relationship between X and Y. <i>(PE #4)</i></span><em>Fail to reject ≠ accept (the sample may be too small), and $\beta_1 = 0$ only rules out a <b>linear</b> relationship.</em></li>
<li><b class="f">FALSE</b> <span>The p-value is the probability that $H_0$ is true.</span><em>It's the probability of data at least this extreme <b>if</b> $H_0$ is true.</em></li>
<li><b class="f">FALSE</b> <span>A large p-value proves $H_0$.</span><em>It only means the data aren't strong enough to reject it.</em></li>
<li><b class="t">TRUE</b> <span>If you reject $H_0$ at α = 0.01, you also reject at α = 0.05.</span><em>p < 0.01 means p < 0.05. The reverse isn't guaranteed.</em></li>
<li><b class="t">TRUE</b> <span>If a 95% CI for $\beta_1$ excludes 0, a two-sided test of $\beta_1 = 0$ rejects at α = 0.05.</span><em>CIs and two-sided tests at matching levels agree.</em></li>
<li><b class="f">FALSE</b> <span>Hypotheses can be written in terms of $\hat p$, $\bar x$ or $\hat\beta_1$.</span><em>Always population parameters: $p$, $\mu$, $\beta_1$.</em></li>
<li><b class="f">FALSE</b> <span>R's <code>Pr(&gt;|t|)</code> is the p-value for a one-sided test.</span><em>It's two-sided. Halve it when the estimate points the way $H_A$ says.</em></li>
<li><b class="f">FALSE</b> <span>The p-value changes when you change α.</span><em>Only the cutoff changes. The p-value comes from the data.</em></li>
</ul>

## Confidence and prediction intervals

<ul class="tf">
<li class="pe"><b class="f">FALSE</b> <span>A 95% CI of 6.8 to 7.3 hours means there's a 95% probability the true mean is between 6.8 and 7.3. <i>(PE #7)</i></span><em>μ is fixed: it's in the interval or not. "95%" describes the procedure: 95% of intervals built this way capture μ.</em></li>
<li><b class="f">FALSE</b> <span>95% of individuals fall inside a 95% CI for the mean.</span><em>A CI is about the <b>mean</b>. Individuals need a prediction interval.</em></li>
<li class="pe"><b class="f">FALSE</b> <span>CIs for a proportion use the t distribution to account for not knowing the SD. <i>(PE #9)</i></span><em>Proportion intervals use z. t is for means when σ is estimated by s (and for regression coefficients).</em></li>
<li><b class="t">TRUE</b> <span>Use t instead of z for a mean when σ is unknown and estimated by s.</span><em>Extra uncertainty from estimating σ makes the interval wider. If σ is given, use z.</em></li>
<li><b class="t">TRUE</b> <span>Larger n → narrower CI; higher confidence → wider CI.</span><em>The SE shrinks like $1/\sqrt n$; more confidence needs a bigger multiplier.</em></li>
<li><b class="t">TRUE</b> <span>At the same x and confidence level, a PI is always wider than a CI for the mean response.</span><em>The PI adds individual scatter: $\sqrt{1 + \tfrac1n + \cdots}$ vs. $\sqrt{\tfrac1n + \cdots}$.</em></li>
<li><b class="f">FALSE</b> <span>A PI is always wider than a CI, at any x values.</span><em>At different x values it can't be determined (PE #17).</em></li>
<li><b class="f">FALSE</b> <span>With enough data, a PI shrinks to zero width.</span><em>Individual scatter σ never goes away; only the CI shrinks to 0.</em></li>
<li><b class="t">TRUE</b> <span>CIs and PIs from a regression are narrowest at $x = \bar x$.</span><em>The $(x^* - \bar x)^2$ term is 0 there.</em></li>
</ul>

## Sampling distributions: CLT and LLN

<ul class="tf">
<li class="pe"><b class="f">FALSE</b> <span>The CLT guarantees that in large samples, the sample <b>values</b> are approximately Normal. <i>(PE #10)</i></span><em>The CLT is about the sample <b>mean</b>. The data keep their own shape.</em></li>
<li><b class="t">TRUE</b> <span>For large n, $\bar X$ is approximately Normal whatever the population's shape.</span><em>That's what the CLT says (finite variance needed).</em></li>
<li><b class="t">TRUE</b> <span>$\text{sd}(\bar X) = \sigma/\sqrt n$.</span><em>Averages are less variable than individuals.</em></li>
<li><b class="f">FALSE</b> <span>The LLN says that after a run of heads, tails becomes more likely.</span><em>Trials are independent. The LLN is about long-run averages, not making up for past results.</em></li>
</ul>

## Variance rules

<ul class="tf">
<li><b class="t">TRUE</b> <span>For independent X and Y, $\text{var}(X - Y) = \text{var}(X) + \text{var}(Y)$.</span><em>Subtracting still adds uncertainty (PE #11: SD = √(16 + 9) = 5).</em></li>
<li><b class="f">FALSE</b> <span>$\text{sd}(X + Y) = \text{sd}(X) + \text{sd}(Y)$.</span><em>Variances add (for independent variables), SDs don't.</em></li>
<li><b class="f">FALSE</b> <span>$\text{var}(aX + b) = a\,\text{var}(X) + b$.</span><em>It's $a^2\,\text{var}(X)$: constants added don't change spread.</em></li>
<li><b class="f">FALSE</b> <span>Standardizing a variable makes it Normal.</span><em>It sets mean 0 and SD 1, but keeps the shape.</em></li>
</ul>

## Assumptions, diagnostics and outliers

<ul class="tf">
<li><b class="t">TRUE</b> <span>If the true relationship isn't linear, the estimates, predictions and inference are all unreliable.</span><em>Linearity is the one assumption whose violation breaks everything.</em></li>
<li><b class="t">TRUE</b> <span>With non-constant error variance, $\hat\beta_0$ and $\hat\beta_1$ are still unbiased, but CIs and tests aren't valid.</span><em>Error assumptions (variance, Normality, independence) break inference, not the estimates.</em></li>
<li><b class="f">FALSE</b> <span>A U-shaped residual plot shows non-constant variance.</span><em>A curve shows non-linearity. A fan (spread growing with x) shows non-constant variance (PE Section 3 #5).</em></li>
<li><b class="t">TRUE</b> <span>Normality of the errors is checked with a histogram or Q-Q plot of the residuals.</span><em>A residuals-vs-x plot can't show it.</em></li>
<li><b class="f">FALSE</b> <span>Transforming only x fixes non-constant variance.</span><em>Transform y ($\log y$, $\sqrt y$), which shrinks large values more.</em></li>
<li><b class="t">TRUE</b> <span>An outlier in y (with a typical x) mostly inflates $\hat\sigma$, giving wider CIs and larger p-values.</span><em>It barely moves the slope; a leverage point (unusual x) can move it a lot.</em></li>
<li><b class="f">FALSE</b> <span>You should always remove outliers before fitting.</span><em>Only if impossible or a clear recording error. Otherwise, fit with and without it and compare.</em></li>
</ul>

## Multiple regression: F tests, R² and adjusted R²

<ul class="tf">
<li><b class="f">FALSE</b> <span>Running a 5% t test on each slope is the same as the overall F test of $H_0: \beta_1 = \cdots = \beta_p = 0$.</span><em>With many tests, the chance that at least one falsely rejects is more than 5%. The F test keeps it at 5% (L15).</em></li>
<li><b class="t">TRUE</b> <span>Rejecting the overall F test means at least one predictor is linearly related to y.</span><em>It doesn't say which one(s).</em></li>
<li><b class="f">FALSE</b> <span>Adding a predictor can make the residual sum of squares larger.</span><em>Never: the bigger model can set the new slope to 0 and copy the smaller one, so RSS goes down or stays the same.</em></li>
<li><b class="f">FALSE</b> <span>If $R^2$ goes up when you add a predictor, the predictor is useful.</span><em>$R^2$ goes up (or stays the same) for <i>any</i> added predictor, even one with true $\beta_k = 0$.</em></li>
<li><b class="t">TRUE</b> <span>Adjusted $R^2$ can decrease when a predictor is added.</span><em>It charges for each predictor, so it drops if the predictor doesn't reduce RSS enough.</em></li>
<li><b class="f">FALSE</b> <span>If the t test for $\beta_k$ isn't significant, $\beta_k = 0$, so drop $x_k$.</span><em>Fail to reject ≠ accept. Dropping predictors by p-value isn't best practice.</em></li>
<li><b class="t">TRUE</b> <span>The partial F statistic can never be negative.</span><em>$\text{RSS}_{red} \ge \text{RSS}_{full}$, so the numerator is ≥ 0.</em></li>
</ul>

## Collinearity and VIF

<ul class="tf">
<li><b class="f">FALSE</b> <span>If no pair of predictors has a correlation near ±1, there's no collinearity problem.</span><em>With 3+ predictors it can be exact while every pairwise correlation is ≈ 0.7 (L16: $x_3 = (x_1 + x_2)/2$). Check the VIF.</em></li>
<li><b class="t">TRUE</b> <span>If one predictor is an exact linear combination of others, least squares has no unique solution.</span><em>Many coefficient sets give the same $\hat y$ and the same minimum RSS. R shows <code>NA</code> ("singularities").</em></li>
<li><b class="f">FALSE</b> <span>Highly (but not perfectly) correlated predictors violate a regression assumption, so the model is invalid.</span><em>No assumption is violated; you can fit and do inference. The slopes just have large SEs. Removing one makes the model more useful.</em></li>
<li><b class="t">TRUE</b> <span>Collinearity makes it less likely you'll reject $H_0: \beta_k = 0$ even when $\beta_k \neq 0$.</span><em>Large SE → $t$ near 0 → large p-value. Lower power.</em></li>
<li><b class="f">FALSE</b> <span>Collinearity makes the model's predictions unreliable.</span><em>Predictions stay stable (any $\tilde\beta_1 + \tilde\beta_2 \approx 5$ gives similar $\hat y$). It's the individual slopes that become unstable.</em></li>
<li><b class="f">FALSE</b> <span>A VIF can be less than 1.</span><em>VIF ≥ 1 always. Above 5 or 10 suggests a problem.</em></li>
<li><b class="f">FALSE</b> <span>Including $x$ and $x^2$ in the same model always causes collinearity.</span><em>Collinearity is about <i>linear</i> association; corr($x$, $x^2$) can be near 0 depending on the range of $x$.</em></li>
</ul>

## Categorical predictors and interactions

<ul class="tf">
<li><b class="f">FALSE</b> <span>A categorical predictor with 4 levels needs 4 indicator variables.</span><em>k − 1 = 3. The level with no indicator is the baseline; a 4th would be exactly collinear with the intercept (L17).</em></li>
<li><b class="t">TRUE</b> <span>In $\hat y = \hat\beta_0 + \hat\beta_1 x_{urban} + \hat\beta_2 x_{suburban}$, the intercept is the expected y for the baseline (rural) group.</span><em>All indicators = 0 means rural, a real group, so the intercept is meaningful here.</em></li>
<li><b class="f">FALSE</b> <span>The coefficient for an indicator is the expected y for that group.</span><em>It's the <b>difference</b> from the baseline. The group's expected y is $\hat\beta_0 + \hat\beta_j$.</em></li>
<li><b class="f">FALSE</b> <span>Changing the baseline level changes the fitted values and $R^2$.</span><em>Same group means, same $\hat y$, same $R^2$ and F test. Only the coefficients' meaning (and signs) change.</em></li>
<li><b class="f">FALSE</b> <span>Coding urban = 1, suburban = 2, rural = 3 as one predictor is equivalent to using indicators.</span><em>It forces that order and equal spacing between adjacent categories' averages.</em></li>
<li><b class="t">TRUE</b> <span>Adding a 0/1 indicator to a model with one quantitative predictor (no interaction) gives two parallel lines.</span><em>The indicator shifts the intercept by $\beta_2$; there's only one slope $\beta_1$.</em></li>
<li><b class="f">FALSE</b> <span>In $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \beta_3 x_1 x_2$ with binary $x_2$, $\beta_1$ is the slope for both groups.</span><em>It's the slope for the $x_2 = 0$ group only. The $x_2 = 1$ slope is $\beta_1 + \beta_3$.</em></li>
<li><b class="t">TRUE</b> <span>An interaction model with a binary predictor gives the same estimated slopes and intercepts as fitting a separate model to each group.</span><em>Same lines (L18 cats: 58 + 24.46w and 54.14 + 20.86w both ways). Inference differs.</em></li>
<li><b class="f">FALSE</b> <span>The interaction model and the separate models assume the same thing about the error variance.</span><em>Interaction model: one shared $\sigma^2$. Separate models: each group gets its own variance.</em></li>
<li><b class="f">FALSE</b> <span>A significant interaction between $x_1$ and $x_2$ means $x_1$ and $x_2$ are highly correlated.</span><em>It means the relationship between $x_1$ and <b>y</b> depends on $x_2$. Correlated predictors is collinearity, a different issue.</em></li>
<li><b class="t">TRUE</b> <span>With a quantitative × quantitative interaction, the slope for $x_1$ is $\beta_1 + \beta_3 x_2$.</span><em>Rearrange: $\beta_0 + (\beta_1 + \beta_3 x_2)x_1 + \beta_2 x_2$.</em></li>
<li><b class="f">FALSE</b> <span>In observational data, a significant vaccine × smoking interaction shows the vaccine works less well for smokers.</span><em>Only a proper experiment would justify a causal conclusion (L18).</em></li>
</ul>

## Logistic regression

<ul class="tf">
<li><b class="f">FALSE</b> <span>Logistic regression predicts whether Y is 0 or 1 directly.</span><em>It estimates $P(Y = 1 \mid x)$. Turning that into a 0/1 call is a separate step (L19).</em></li>
<li><b class="t">TRUE</b> <span>A linear model for a probability can predict values below 0 even at realistic values of x.</span><em>L19: $0.65 - 0.003(225) = -0.025$ for an income of \$225k.</em></li>
<li><b class="f">FALSE</b> <span>Odds of 4 mean a 4% probability.</span><em>Odds = $p/(1-p)$. Odds 4 ↔ $p = 4/5 = 0.8$ ("4 to 1").</em></li>
<li><b class="t">TRUE</b> <span>When $p = 0.5$, the log odds are 0.</span><em>Odds = 1 and $\log(1) = 0$. Below 0.5 the log odds are negative, above 0.5 positive.</em></li>
<li><b class="f">FALSE</b> <span>Odds must be between 0 and 1.</span><em>Probabilities are; odds can be any nonnegative value (p = 0.9 → odds 9).</em></li>
<li><b class="f">FALSE</b> <span>In logistic regression, $\hat\beta_1$ is the change in probability for a 1-unit difference in x.</span><em>It's the change in <b>log odds</b>. The probability change isn't constant: it's largest in the middle of the S-curve.</em></li>
<li><b class="t">TRUE</b> <span>A 1-unit difference in x multiplies the predicted odds by $e^{\hat\beta_1}$.</span><em>Additive $\hat\beta_1$ in log odds → multiplicative $e^{\hat\beta_1}$ in odds.</em></li>
<li><b class="f">FALSE</b> <span>In logistic regression, $\hat\beta_0$ is the height where the curve crosses the y-axis.</span><em>The height at $x = 0$ is $e^{\hat\beta_0}/(1 + e^{\hat\beta_0})$. $\beta_0$ shifts the curve left or right.</em></li>
<li><b class="t">TRUE</b> <span>A larger $|\beta_1|$ gives a steeper logistic curve, and $\beta_1 < 0$ makes it decrease.</span><em>The sign gives direction, the size gives steepness.</em></li>
<li><b class="f">FALSE</b> <span>If $\hat\beta_1 = 0.05$, a 2-unit difference in x doubles the odds.</span><em>Odds double when $e^{0.05d} = 2$, so $d = \log 2/0.05 \approx 13.9$.</em></li>
</ul>

## Logistic regression: assumptions, deviance and tests

<ul class="tf">
<li><b class="f">FALSE</b> <span>Logistic regression can model a probability that rises with x and then falls.</span><em>The logistic curve only rises ($\beta_1 > 0$) or only falls ($\beta_1 < 0$) over the whole range of x (L20: driving test vs age).</em></li>
<li><b class="f">FALSE</b> <span>Logistic regression assumes the error terms are independent and normally distributed.</span><em>There's no error term. It assumes the Y values are independent <b>given x</b>.</em></li>
<li><b class="t">TRUE</b> <span>Sequential credit card transactions for the same person can violate the independence assumption.</span><em>If the card is stolen, one fraudulent transaction makes the next one likely fraudulent too.</em></li>
<li><b class="f">FALSE</b> <span>Collinearity is not a problem in logistic regression.</span><em>Exact collinearity: can't fit. Approximate: large uncertainty in the coefficients.</em></li>
<li><b class="f">FALSE</b> <span>We judge a logistic regression fit by its $R^2$.</span><em>We use the deviance. Smaller deviance = predicted probabilities closer to the observed 0s and 1s.</em></li>
<li><b class="t">TRUE</b> <span>The null model predicts the same probability for every observation.</span><em>All slopes are 0, so only $\beta_0$ is left.</em></li>
<li><b class="f">FALSE</b> <span>To compare a reduced and a full model, use the F distribution with the difference in deviances.</span><em>Compare the difference in deviances to a $\chi^2$ distribution with df = df(reduced) − df(full).</em></li>
<li><b class="t">TRUE</b> <span>In the test against the null model, the $\chi^2$ degrees of freedom equal the number of predictors.</span><em>$(n - 1) - (n - p - 1) = p$.</em></li>
<li><b class="f">FALSE</b> <span>In R, predict(model, newdata) returns the predicted probability for a glm logistic model.</span><em>It returns the log odds (1.106 at reading = 18). Add type = "response" for the probability (0.751). Python's .predict() gives the probability by default.</em></li>
<li><b class="f">FALSE</b> <span>If neither word nor math is significant on its own, adding both can't significantly improve the model.</span><em>L20: z-test p-values 0.086 and 0.233, but the joint χ² test gives p = 0.032.</em></li>
<li><b class="t">TRUE</b> <span>A calibrated model with $\hat p = 0.75$ for some group should see about 75% of that group with Y = 1.</span><em>Roughly, not exactly, because of randomness. Bucket $\hat p$ when x values aren't repeated.</em></li>
<li><b class="f">FALSE</b> <span>When Python prints 1 - stats.chi2.cdf(...) = 0.0, the p-value is exactly zero.</span><em>It's a rounding limit. stats.chi2.sf gives 1.5e-18; report p < 0.001.</em></li>
</ul>

## Time series and autocorrelation

<ul class="tf">
<li><b class="f">FALSE</b> <span>If the errors are correlated, the least squares estimates of the slope and intercept are biased.</span><em>They're still unbiased (right on average). What breaks is the inference: the usual CIs and tests aren't valid (L21).</em></li>
<li><b class="t">TRUE</b> <span>Runs of all-positive and all-negative residuals, plotted in data order, suggest positive correlation in the errors.</span><em>Positive errors followed by positive, negative by negative.</em></li>
<li><b class="f">FALSE</b> <span>A diagonal shape in the plot of residual i vs residual i+1 means the errors are independent.</span><em>Independent → symmetric blob. Diagonal → correlated.</em></li>
<li><b class="f">FALSE</b> <span>In an AR(1) model, the lag 2 autocorrelation is zero because $Y_{t-2}$ isn't in the model.</span><em>$Y_t$ and $Y_{t-2}$ are linked through $Y_{t-1}$, so the lag 2 autocorrelation is nonzero. It's the lag 2 <b>partial</b> autocorrelation that is ≈ 0.</em></li>
<li><b class="t">TRUE</b> <span>The lag 0 autocorrelation is always 1.</span><em>It's the correlation of Y with an identical copy of itself.</em></li>
<li><b class="t">TRUE</b> <span>The lag 1 partial autocorrelation equals the lag 1 autocorrelation.</span><em>There are no values in between to account for.</em></li>
<li><b class="f">FALSE</b> <span>For an AR(2) model, the regular autocorrelations cut off after lag 2.</span><em>The autocorrelations trail off. The <b>partial</b> autocorrelations cut off after lag 2.</em></li>
<li><b class="f">FALSE</b> <span>With 52 observations, the lag 1 autocorrelation is computed from 52 pairs.</span><em>Only 51 pairs: $(y_1, y_2), \dots, (y_{51}, y_{52})$. Lag k uses n − k pairs.</em></li>
<li><b class="f">FALSE</b> <span>Any nonzero sample partial autocorrelation means that lag belongs in the model.</span><em>Sample values are never exactly 0. Only values outside the dashed lines are too big to be random chance.</em></li>
<li><b class="f">FALSE</b> <span>A forecast two steps ahead is as reliable as a forecast one step ahead.</span><em>It plugs in a predicted value we don't actually know, so there's extra uncertainty; and the past pattern may not continue.</em></li>
<li><b class="t">TRUE</b> <span>An AR(1) model can be fit with ordinary least squares by regressing $Y_t$ on a lagged column $Y_{t-1}$.</span><em>Eggs: lm(eggprice ~ eggprice_lag1) gives 0.329 + 0.911 × last week's price.</em></li>
<li><b class="f">FALSE</b> <span>The partial correlogram is the only valid way to choose how many lags to include.</span><em>It's one quick and simple strategy; other procedures exist, as for choosing predictors in regression.</em></li>
</ul>

## Correlated errors and generalized least squares

<ul class="tf">
<li><b class="t">TRUE</b> <span>Adding a predictor to a regression can sometimes make correlated-looking errors appear independent.</span><em>The correlation can come from an omitted predictor that's similar week to week, like weather or road construction (L22).</em></li>
<li><b class="f">FALSE</b> <span>In the AR(1) error model, we include an intercept: $\varepsilon_t = \beta_0 + \rho\,\varepsilon_{t-1} + w_t$.</span><em>No intercept, so that $E(\varepsilon_t) = \rho E(\varepsilon_{t-1}) + E(w_t) = 0$.</em></li>
<li><b class="f">FALSE</b> <span>In the AR(1) error model, $\rho$ can be any real number.</span><em>We assume $-1 \le \rho \le 1$ because it's a correlation. With $|\rho| > 1$ the errors couldn't all have the same variance.</em></li>
<li><b class="t">TRUE</b> <span>In the AR(1) error model, the $w_t$ terms are independent.</span><em>$w_t \overset{iid}{\sim} N(0, \sigma^2)$. The correlation in $\varepsilon_t$ comes entirely from the $\rho\,\varepsilon_{t-1}$ term.</em></li>
<li><b class="f">FALSE</b> <span>Generalized least squares minimizes the same sum of squared residuals as OLS.</span><em>GLS minimizes a more complicated expression that includes $\rho$, so its coefficients differ slightly (Example 1: slope 1.669 vs 1.742).</em></li>
<li><b class="t">TRUE</b> <span>In the gls output, Phi is the estimated lag 1 autocorrelation of the errors.</span><em>Example 1: Phi = 0.919.</em></li>
<li><b class="f">FALSE</b> <span>If the GLS residuals still look correlated, the AR(1) model must be wrong.</span><em>GLS residuals can look correlated even when the model is correct. Diagnose with the OLS residuals, then fit GLS.</em></li>
<li><b class="f">FALSE</b> <span>To predict y for a given x at an arbitrary, unspecified time point, add $\hat\rho\,\hat e_T$ to the fitted line.</span><em>That term is only for forecasting the <b>next</b> point after the last observation, $\hat y_{T+1}$.</em></li>
<li><b class="t">TRUE</b> <span>Sorting rows by y can make independent errors look autocorrelated.</span><em>L22 Example 2: simulated independent errors, sorted by y, gave runs in the residual plot and a big lag 1 partial autocorrelation. The order has no meaning, so an AR(1) model would be wrong.</em></li>
<li><b class="f">FALSE</b> <span>corAR1(form = ~1) works no matter how the rows are ordered.</span><em>~1 uses the row order as the time order, so the rows must be in the order the data were collected.</em></li>
</ul>

## Mixed effects models

<ul class="tf">
<li><b class="t">TRUE</b> <span>Correlated error terms can arise even when data are not collected over time.</span><em>Grouped data (students at schools, patients at hospitals) can have errors correlated within each group (L23).</em></li>
<li><b class="f">FALSE</b> <span>In the within-school model, errors for students at different schools have correlation $\rho$.</span><em>$\text{corr}(\varepsilon_{ij}, \varepsilon_{k\ell}) = 0$ for $j \ne \ell$. Only students at the same school are correlated.</em></li>
<li><b class="t">TRUE</b> <span>Generalized least squares can be used with correlation structures other than AR(1).</span><em>It can assume within-group correlation instead.</em></li>
<li><b class="f">FALSE</b> <span>In $y_{ij} = \beta_0 + \alpha_j + \beta_1 x_{ij} + \varepsilon_{ij}$, one school is the baseline with $\alpha = 0$.</span><em>Every school gets an offset, and the offsets are constrained to average 0.</em></li>
<li><b class="t">TRUE</b> <span>With $\frac1J\sum\alpha_j = 0$, the predicted score for a student whose school is unknown is $\hat\beta_0 + \hat\beta_1 x$.</span><em>$\beta_0 + \beta_1 x$ is the average line across schools.</em></li>
<li><b class="f">FALSE</b> <span>School should be a fixed effect because we want to know each school's average score.</span><em>The schools are a random sample; usually the variability of the offsets is what's interesting, so school is a random effect.</em></li>
<li><b class="t">TRUE</b> <span>Urban/suburban/rural region is naturally a fixed effect.</span><em>All 3 levels are in the data and each level's coefficient is of interest.</em></li>
<li><b class="t">TRUE</b> <span>A model with both random and fixed effects is called a mixed effects model.</span><em>$\alpha_j$ random (per group), $\beta_1$ fixed (shared across groups).</em></li>
<li><b class="f">FALSE</b> <span>In a random-slopes model, every school has slope $\beta_1$.</span><em>School $j$'s slope is $\beta_1 + c_j$. $\beta_1$ is the average slope across schools.</em></li>
<li><b class="t">TRUE</b> <span>In repeated measures data, each subject can be treated as its own group with its own offset.</span><em>Chick weights: $y_{jt} = \beta_0 + \alpha_j + \beta_1\,\text{diet}_j + \beta_2\,\text{time} + \varepsilon_{jt}$, optionally with AR(1) errors within each chick.</em></li>
</ul>
