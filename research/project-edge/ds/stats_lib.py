import numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
from scipy import stats
rng=np.random.default_rng(2026)
def dec(a): a=np.asarray(a,float); return np.where(a>0,1+a/100,1+100/-a)
def be(a): a=np.asarray(a,float); return np.where(a>0,100/(a+100),-a/(-a+100))
def wilson(w,n,z=1.96):
    if n==0: return (np.nan,np.nan)
    p=w/n; d=1+z*z/n; c=p+z*z/(2*n); h=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n)); return ((c-h)/d,(c+h)/d)
def cluster_t(x,g):
    """mean of x with night-cluster robust SE (CR1); two-sided p vs 0 using t(G-1). returns mean,se,p,G"""
    x=np.asarray(x,float); g=np.asarray(g); n=len(x)
    if n<3: return (x.mean() if n else np.nan,np.nan,np.nan,0)
    m=x.mean(); u=pd.Series(x-m).groupby(g).sum().values; G=len(u)
    if G<2: return (m,np.nan,np.nan,G)
    v=(G/(G-1))*(u**2).sum()/n**2; se=np.sqrt(v)
    se_iid=x.std(ddof=1)/np.sqrt(n); se=max(se,se_iid)   # house convention: max(iid, cluster)
    t=m/se if se>0 else np.nan; p=2*stats.t.sf(abs(t),G-1) if se>0 else np.nan
    return (m,se,p,G)
def cell(d,label,profit='profit',price='price',night='slate',res='res'):
    """d: graded rows (W/L only). flat 1u. returns dict"""
    d=d[d[res].isin(['W','L'])]; n=len(d)
    if n==0: return dict(cell=label,n=0)
    w=(d[res]=='W').sum(); pr=d[profit].values; m,se,p,G=cluster_t(pr,d[night].values)
    lo,hi=wilson(w,n); b=be(d[price].values).mean()
    return dict(cell=label,n=n,W=int(w),L=int(n-w),hit=w/n,hit_lo=lo,hit_hi=hi,BE=b,gap_pp=100*(w/n-b),units=pr.sum(),roi=m,roi_lo95=m-1.96*se if se==se else np.nan,roi_hi95=m+1.96*se if se==se else np.nan,nights=G,p_two=p)
def bh(pvals,M_extra=0):
    """BH q-values for a list of p (NaN ignored) in a family of size len(valid)+M_extra, where the M_extra prior tests are
    conservatively assumed NOT to precede ours in rank (p=1 placeholders; lenient to us, flagged in report)."""
    p=np.array(pvals,float); ok=~np.isnan(p); q=np.full(len(p),np.nan)
    pv=p[ok]; M=len(pv)+M_extra; o=np.argsort(pv); r=np.arange(1,len(pv)+1)
    adj=pv[o]*M/r; adj=np.minimum.accumulate(adj[::-1])[::-1]; adj=np.minimum(adj,1)
    out=np.empty(len(pv)); out[o]=adj; q[ok]=out; return q

def logit_cluster(y,x,g):
    """logistic y~1+x (Newton), cluster-robust sandwich by g. returns params, se"""
    X=np.column_stack([np.ones(len(x)),x]); b=np.zeros(2)
    for _ in range(50):
        p=1/(1+np.exp(-X@b)); W=p*(1-p); H=X.T@(X*W[:,None]); step=np.linalg.solve(H,X.T@(y-p)); b=b+step
        if abs(step).max()<1e-10: break
    p=1/(1+np.exp(-X@b)); W=p*(1-p); Hinv=np.linalg.inv(X.T@(X*W[:,None]))
    sc=X*(y-p)[:,None]; gi=pd.factorize(g)[0]; S=np.zeros((gi.max()+1,2)); np.add.at(S,gi,sc)
    G=len(S); V=Hinv@(S.T@S)@Hinv*G/(G-1); return b,np.sqrt(np.diag(V))
