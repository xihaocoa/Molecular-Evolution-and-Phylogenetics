# Observed and corrected distances
p <- c(0.05, 0.15, 0.35, 0.6)
stopifnot(all(p >= 0 & p < 0.75))
data.frame(p, JC69 = -0.75 * log1p(-4*p/3))
