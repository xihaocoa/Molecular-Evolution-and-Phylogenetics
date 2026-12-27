# Allele frequency and heterozygosity
n <- c(AA=12, Aa=18, aa=10)
p <- unname((2*n["AA"] + n["Aa"]) / (2*sum(n)))
c(p=p, H_obs=unname(n["Aa"]/sum(n)), H_exp=2*p*(1-p))
# p = 0.525, H_obs = 0.45, H_exp = 0.49875
