library(ape)
nw <- paste0("(((A:3,B:3):2,C:5):1,",
             "(D:4,(E:2,F:2):2):2);")
tr <- read.tree(text = nw)
stopifnot(is.rooted(tr), is.ultrametric(tr))
sort(branching.times(tr))
sum(tr$edge.length)
gammaStat(tr)
ltt.plot(tr, log = "")
