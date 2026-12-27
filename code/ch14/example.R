# Agreement between independent tree draws
p <- c(0.8,0.1,0.1)
q <- c(0.6,0.3,0.1)
c(agree=sum(p*q), disagree=1-sum(p*q))
