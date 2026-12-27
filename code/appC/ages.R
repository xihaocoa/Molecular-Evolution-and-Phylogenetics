library(ape)
tr <- read.tree("chronogram.nwk")
tips <- read.delim("tips.tsv", stringsAsFactors=FALSE)
stopifnot(!anyDuplicated(tr$tip.label))
ix <- match(tr$tip.label, tips$id)
stopifnot(!anyNA(ix), nrow(tips) == Ntip(tr))
droot <- node.depth.edgelength(tr)[seq_len(Ntip(tr))]
ages <- tips$age_before_present[ix]
stopifnot(max(abs(droot + ages - 8)) < 1e-9)
paths <- cophenetic.phylo(tr)
paths[c("Moss_A","Moss_G"),c("Moss_B","Moss_H")]
