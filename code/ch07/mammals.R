d <- transform(MASS::mammals, x=log10(body), y=log10(brain))
fit <- lm(y ~ x, data=d)
stopifnot(nrow(d)==62, abs(sum(hatvalues(fit))-2)<1e-8)
e <- residuals(fit)
c(loo_mse = mean((e/(1-hatvalues(fit)))^2),
  smear = mean(10^e), sse = sum(e^2))
