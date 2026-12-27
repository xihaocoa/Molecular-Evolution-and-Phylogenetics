# The four-point condition
d <- c(AB=7, AC=3, AD=8, BC=8, BD=13, CD=7)
s <- c("AB/CD"=sum(d[c("AB","CD")]), "AC/BD"=sum(d[c("AC","BD")]),
       "AD/BC"=sum(d[c("AD","BC")]))
print(s)
names(which.min(s))
