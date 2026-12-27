# Lineage counts and tree length
g <- c(2,1,1)
u <- cumsum((2:4)*g)
T_len <- tail(u,1)
c(total=T_len, gamma=(mean(head(u,-1))-T_len/2)*sqrt(24)/T_len)
