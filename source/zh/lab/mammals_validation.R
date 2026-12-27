# Additional checks for Appendix K. Run from any directory with R + MASS.
d <- transform(MASS::mammals, id=rownames(MASS::mammals),
               x=log10(body), y=log10(brain))
m <- lm(y ~ x, data=d)
yhat <- fitted(m)
logres <- residuals(m)
d$h <- hatvalues(m)
d$cook <- cooks.distance(m)
d$deleted <- logres/(1-d$h)
d$influence <- rstudent(m)
print(d[order(-d$h)[1:6], c("id","h","cook")],digits=6)
print(d[d$id %in% c("African elephant","Asian elephant","Human","Water opossum"), c("id","x","y","h","cook","deleted","influence")],digits=7)
smear <- mean(10^logres)
report <- function(fit, rows) {
  x <- d[rows,,drop=FALSE]
  mu <- as.numeric(predict(fit,newdata=x))
  ratio <- mean(10^residuals(fit))
  data.frame(id=x$id, log_prediction=mu, median_g=10^mu,
             mean_g=ratio*10^mu, log_error=x$y-mu)
}
for (group in list(elephants=c("African elephant","Asian elephant"),
                   bats=c("Big brown bat","Little brown bat"))) {
  i <- match(group,d$id); f <- lm(y~x,data=d[-i,])
  print(coef(f)); print(range(d$body[-i]))
  print(report(f,i),digits=7)
  print(c(pair_mse=mean(report(f,i)$log_error^2),
          single_mse=mean(d$deleted[i]^2)))
}
pred <- function(i) {
  f <- lm(y~x,data=d[-i,]); u <- predict(f,newdata=d[i,])
  c(log=unname(u), med=10^unname(u),
    mean=10^unname(u)*mean(10^residuals(f)),
    null=mean(d$y[-i]))
}
cv <- t(sapply(seq_len(nrow(d)),pred))
print(c(training_mse=mean(logres^2), loo_mse=mean((d$y-cv[,"log"])^2),
        null_mse=mean((d$y-cv[,"null"])^2),
        geom_rmse_factor=10^sqrt(mean((d$y-cv[,"log"])^2)),
        loo_mae_log=mean(abs(d$y-cv[,"log"])),
        loo_mse_g_naive=mean((d$brain-cv[,"med"])^2),
        loo_mse_g_smear=mean((d$brain-cv[,"mean"])^2),
        max_loo_error=max(abs(logres/(1-d$h)-(d$y-cv[,"log"])))))
for (z in c(1,10,100,1000)) {
  q <- data.frame(x=log10(z))
  a <- predict(m,q,interval="confidence")
  b <- predict(m,q,interval="prediction")
  print(c(body=z,med_g=10^a[1],mean_g=10^a[1]*smear,
          geometric_LO=10^a[2],geometric_HI=10^a[3],
          prediction_LO=10^b[2],prediction_HI=10^b[3]))
}
print(c(scale=10^coef(m)[1], fold2=2^coef(m)[2],
        normal_correction=exp((log(10)*summary(m)$sigma)^2/2),
        fitted_grams_human=10^predict(m,d[d$id=="Human",])))
# Optional CSV used only by the typesetter for the original printed plots.
args <- commandArgs(trailingOnly=TRUE)
if(length(args)>0) write.csv(transform(d, resid=logres),args[1],row.names=FALSE)

