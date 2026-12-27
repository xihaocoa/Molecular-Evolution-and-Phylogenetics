# Two estimators from a folded spectrum
n <- 8
xi <- c(2,1,0,1)
i <- seq_along(xi)
c(theta_pi=sum(xi*i*(n-i)/choose(n,2)),
  theta_W=sum(xi)/sum(1/seq_len(n-1)))
