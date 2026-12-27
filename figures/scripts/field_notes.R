# Run from the repository root with Rscript figures/scripts/field_notes.R
# Input counts are the worked example in X. Cao's original notes.
# The five Wright-Fisher illustrations are simulations. No Buri data are fitted.
out <- 'source/plates'
dat <- 'figures/data'
dir.create(out, recursive=TRUE, showWarnings=FALSE)
dir.create(dat, recursive=TRUE, showWarnings=FALSE)
a <- c(1469,138,5)
n <- sum(a)
m <- a[2]+2*a[3]
q <- m/(2*n)
p <- 1-q
e <- n*c(p*p,2*p*q,q*q)
chisq <- sum((a-e)^2/e)
h <- seq(m%%2,min(m,2*n-m),by=2)
i <- (2*n-m-h)/2
j <- (m-h)/2
lw <- h*log(2)-lfactorial(i)-lfactorial(h)-lfactorial(j)
pr <- exp(lw-max(lw))
pr <- pr/sum(pr)
p.exact <- sum(pr[pr<=pr[h==a[2]]+1e-12])
write.csv(data.frame(genotype=c('AA','Aa','aa'),observed=a,expected=e,
                     contribution=(a-e)^2/e),file.path(dat,'moths.csv'),row.names=FALSE)
cat("HWE",p,q,chisq,pchisq(chisq,1,lower.tail=FALSE),p.exact,"\n")
stopifnot(abs(sum(pr)-1)<1e-10,abs(chisq-0.8309482)<1e-6)
# Each column is one population. The first row is generation zero.
wf <- function(M=32, G=19, B=107, s=0) {
    stopifnot(M>0,M%%2==0,s > -1,G>=1,B>=1)
    f <- matrix(0,G+1,B)
    f[1,] <- 0.5
    for (g in seq_len(G)) {
        p <- f[g,]
        w <- p*(1+s)/(1+s*p)
        f[g+1,] <- rbinom(B,M,w)/M
    }
    f
}
RNGkind("Mersenne-Twister","Inversion","Rejection")
set.seed(1854)
x <- 0:10/10
y <- rbinom(length(x),32,x)/32
z <- rbinom(length(x),32,y)/32
write.csv(data.frame(p0=x,p1=y,p2=z),file.path(dat,'two_draws.csv'),row.names=FALSE)
set.seed(1956)
f <- wf()
write.csv(data.frame(g=0:19,f),file.path(dat,'drift107.csv'),row.names=FALSE)
summarise <- function(f,M,s) {
    v <- f[nrow(f),]
    data.frame(copies=M,s=s,g=nrow(f)-1,replicates=length(v),
               lost=sum(v==0),variable=sum(v>0 & v<1),fixed=sum(v==1),
               endpoint.mean=mean(v),H=mean(2*v*(1-v)))
}
sizes <- c(10,20,30,40)
slopes <- c(-.5,-.1,.1,.5)
set.seed(1931)
d <- lapply(sizes,function(m) wf(m,40,107))
set.seed(1930)
sel <- lapply(slopes,function(s) wf(32,40,107,s))
results <- rbind(summarise(f,32,0),
   do.call(rbind,Map(summarise,d,sizes,0)),
   do.call(rbind,Map(summarise,sel,32,slopes)))
print(results)
print(data.frame(x,y,z))
print(f[1:5,1:4])
write.csv(results,file.path(dat,'endpoints.csv'),row.names=FALSE)
stopifnot(all(results$lost+results$fixed+results$variable==107),
          all(f[1,]==.5), all(f>=0 & f<=1))
ink <- '#192734'
blue <- '#244e80'
red <- '#973c20'
sheet <- function(name,w,h) {
    pdf(file.path(out,paste0(name,'.pdf')),width=w,height=h,
        family='Times',pointsize=11,useDingbats=FALSE)
    par(mar=c(3.4,3.9,1.2,.9),mgp=c(2.1,.55,0),las=1,tcl=-.25,
        col.axis=ink,col.lab=ink,col=ink,bty='l',xaxs='i',yaxs='i')
}
finish <- function() invisible(dev.off())
sheet('mating',4.4,3.4)
par(mar=c(1,1,1,1))
plot.new()
plot.window(c(-.28,1.05),c(-.22,1.04),asp=1)
u <- c(0,.6,1)
for(i in 1:2) for(j in 1:2) {
    rect(u[i],u[j],u[i+1],u[j+1],col=if(i==j)'#eeeeee' else '#d1deeb',border='white',lwd=2)
    text(mean(u[i:(i+1)]),mean(u[j:(j+1)]),c('AA     0.36','Aa     0.24','Aa     0.24','aa     0.16')[2*i+j-2])
}
text(c(.3,.8),-.09,c('A   0.60','a   0.40'))
text(-.14,c(.30,.8),c('A   0.60','a   0.40'))
finish()
for(i in 1:2){
 sheet(paste0('draw',i),5.9,3.1)
 plot(x,y,pch=16,cex=1.1,col=blue,xlab='Starting frequency',ylab='Observed frequency',xlim=c(-.025,1.025),ylim=c(-.035,1.035))
 abline(0,1,col='grey45',lty=2)
 if(i==2){
    segments(x,y,x,z,col='grey55')
    points(x,z,col=red,pch=1,lwd=1.6,cex=1.4)
    legend('topleft',legend=c('First draw','Second draw'),pch=c(16,1),col=c(blue,red),bty='n',inset=.015)
 }
 finish()
}
pathplot <- function(X,title,all=FALSE) {
 g <- 0:(nrow(X)-1)
 matplot(g,X[,seq_len(if(all)ncol(X) else 18)],type='l',lty=1,
         col=if(all) '#27426032' else '#364F6866',lwd=.72,
         xlim=range(g),ylim=c(-.015,1.015),xlab='Generation',ylab='Frequency of B',
         main=title)
 abline(h=.5,col='grey48',lty=3)
 lines(g,rowMeans(X),lwd=2.1,col=red)
}
sheet('drift',6.3,3.45)
pathplot(f,'',TRUE)
axis(1,at=19)
finish()
for (k in 1:2) {
 sheet(c('size','effect')[k],7.1,4.95)
 par(mfrow=c(2,2),mar=c(3.2,3.6,1.6,.8),mgp=c(1.94,.45,0),cex=.98)
 for (i in 1:4) {
   if(k==1) pathplot(d[[i]],paste('M =',sizes[i]))
   if(k==2) pathplot(sel[[i]],sprintf('s = %+.1f',slopes[i]))
 }
 finish()
}
