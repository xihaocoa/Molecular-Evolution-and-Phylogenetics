# Observation error and frequency
p <- c(0.1,0.5,0.9)
a <- 0.02
b <- 0.08
data.frame(p, observed=a+(1-a-b)*p)
