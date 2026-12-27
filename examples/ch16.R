# Clock residuals
expected <- c(0.01,0.02,0.03)
observed <- c(0.008,0.025,0.031)
data.frame(expected, observed, residual=observed-expected)
