# Increments and accumulation
n <- c(10,100,1000,10000)
data.frame(n, last=1/n, total=sapply(n,function(k) sum(1/seq_len(k))))
