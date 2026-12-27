# Log loss for probability forecasts
p <- rbind(A=c(0.99,0.005), B=c(0.60,0.20))
-rowMeans(log(p))
