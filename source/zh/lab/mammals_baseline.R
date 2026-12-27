# Independently reproducible with R and the recommended MASS package.
# Outputs empirical summaries for Appendix K. Brain (g), body (kg).
d <- MASS::mammals
d$id <- rownames(d)
d$x <- log10(d$body)
d$y <- log10(d$brain)
stopifnot(nrow(d)==62, all(d$body>0), all(d$brain>0))
m <- lm(y ~ x, d)
s <- summary(m)
cat("R", as.character(getRversion()),"MASS",as.character(packageVersion("MASS")),"\n")
print(coef(s),digits=7)
print(c(n=nrow(d),s_xx=sum((d$x-mean(d$x))^2),mean_x=mean(d$x),mean_y=mean(d$y),resid_sd=s$sigma,R2=s$r.squared))
print(confint(m))
print(head(d[order(d$x),c("id","body","brain")],3))
print(tail(d[order(d$x),c("id","body","brain")],3))
fits <- lapply(c(0,1,10,100,1000),function(x) if (x>0) predict(m,data.frame(x=log10(x)),interval="prediction") else NULL)
print(fits[-1])
d$hat <- hatvalues(m); d$logres <- residuals(m); d$cook <- cooks.distance(m)
print(d[order(-d$cook)[1:6],c("id","body","brain","hat","logres","cook")],digits=5)
print(sapply(c("Human","African elephant","Asian elephant","Little brown bat"),function(z) coef(lm(y~x,d,subset=id!=z))[2]))
print(c(mse_training=mean(resid(m)^2),mse_loo=mean((resid(m)/(1-hatvalues(m)))^2)))
print(c(sum_log= sum(resid(m)),sum_squared=sum(resid(m)^2),
        smear=mean(10^resid(m)), raw_r2=summary(lm(brain~body,d))$r.squared))
q <- cut(d$x,breaks=quantile(d$x,probs=0:4/4),include.lowest=TRUE)
print(tapply(d$logres,q,mean))
print(tapply(d$logres,q,sd))
print(lm(y~x,I(d[order(d$x),][1:31,]))$coefficients)
print(lm(y~x,I(d[order(d$x),][32:62,]))$coefficients)

