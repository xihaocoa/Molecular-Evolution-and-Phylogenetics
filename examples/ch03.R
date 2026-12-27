# Distance between two tips
depth <- c(B=6, D=6, x=1)
sum(depth[c("B","D")]) - 2*unname(depth["x"])
# 10
