# Richness and Shannon entropy
H <- function(x) {
  p <- x[x>0]/sum(x)
  -sum(p*log(p))
}
c(even=H(rep(10,10)), skewed=H(c(91,rep(1,9))))
