# Interaction and scale
y <- c(2,4,6,12)
contrast <- function(x) sum(x*c(1,-1,-1,1))
c(raw=contrast(y), log_scale=contrast(log(y)))
