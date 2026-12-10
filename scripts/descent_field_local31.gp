\\ Factor the primitive absolute polynomial over the four required completions.
\\ Row entries are (ramification index, residue degree, field discriminant exponent).
localfieldrows(P,p,scale)=
{
  my(g=subst(P,x,scale*x));g/=content(g);
  my(F=factorpadic(g,p,160),out=vector(matsize(F)[1]));
  for(i=1,#out,
    my(f=F[i,1],h=liftall(f),n=poldegree(h),prec=padicprec(f,p));
    if(F[i,2]!=1||pollead(h)!=1||n*prec<=2*valuation(poldisc(h),p),
       error("Insufficient local factor precision"));
    my(nf=nfinit([h,[p]]),pr=idealprimedec(nf,p));
    if(#pr!=1||pr[1].e*pr[1].f!=n,error("Local factor degree"));
    out[i]=[pr[1].e,pr[1].f,valuation(nf.disc,p)];
  );
  if(vecsum(apply(v->v[1]*v[2],out))!=124,error("Local decomposition degree"));
  out;
}
verifylocalfield(P)=
{
  my(primes=[2,3,5,31],scale=[2,1/27,1/125,1]);
  my(types=[[[1,2,0],[1,4,0],[1,6,0],[1,12,0],[2,4,8],[2,6,12],[2,12,24],[8,2,28]],
            [[1,2,0],[1,4,0],[1,8,0],[2,4,4],[2,8,8]],
            [[2,1,1],[2,2,2],[2,4,4],[2,8,8]],
            [[2,1,1],[2,3,3],[6,1,5],[6,3,15],[10,1,9]]]);
  my(counts=[[4,1,2,1,1,2,1,2],[6,8,2,4,2],[2,2,6,4],[2,2,2,2,6]],disc=vector(4));
  if(poldegree(P)!=124||poldegree(gcd(Mod(1,19)*P,Mod(1,19)*deriv(P)))!=0,
     error("Absolute conjugate polynomials repeat"));
  for(i=1,4,
     my(a=localfieldrows(P,primes[i],scale[i]),s=Set(a));
     if(s!=types[i]||apply(v->#select(u->u==v,a),s)!=counts[i],error("Local decomposition"));
     disc[i]=vecsum(apply(v->v[3],a)));
  if(disc!=[112,32,62,102],error("Absolute discriminant exponents"));
  1;
}

\\ Isolate the marked degree-one dyadic root by evaluating the Tate pairing.
markval(a)=valuation(lift(a),2);
markroot(f,seed,Y)=
{
  my(g=f/2^vecmin(apply(markval,Vec(f))),dg=deriv(g),t=seed);
  if(markval(subst(g,x,t))<=2*markval(subst(dg,x,t)),error("Dyadic Hensel seed"));
  t+=(1+Y+Y^2+Y^3)*O(2^500);
  for(i=1,9,t-=subst(g,x,t)/subst(dg,x,t));
  t=Mod(liftall(truncate(lift(t))),Y.mod);
  my(v=markval(subst(dg,x,t)),n=markval(subst(g,x,t)));
  if(n<=2*v||n-v<160,error("Dyadic Hensel precision"));
  t+(1+Y+Y^2+Y^3)*O(2^min(250,n-v));
}
markresidue(u,r,s)=u[1]+r*u[2]+s*(u[3]+r*u[4]);
markmatrix(rows,r)=matrix(7,7,i,j,my(c=rows[i][j]);(c[1]+c[2]*r)/c[3]);
markpoint(blocks,r,phi,Y)=
{
  my(q=1/4,A=sum(i=1,4,markmatrix(blocks[i],r)*prod(j=1,4,if(i==j,1,(q-j+1)/(i-j)))));
  my(P=charpoly(A),B=matconcat(vector(7,i,(A^(i-1))[,1])));
  if(matdet(B)==0,error("Fibre power basis"));
  my(seed=10302911459641634669108914198446049542144+30754922668713811517126322811027308855296*phi);
  my(h=markroot(subst(P,x,x/2^16),seed,Y)/2^16);
  my(values=vector(7,i,h^(i-1))*B^-1);
  if(markval(values[1]-1)<20,error("Fibre normalization"));
  Col(concat([1,q],values[2..6]));
}
markhalf(d,res,Y)=
{
  my(v=markval(d));if(v%2,error("Odd lift discriminant"));
  my(u=d/2^v);
  for(i=1,16,for(j=1,16,my(t=res[i]+2*res[j]);if(markval(t^2-u)>=3,
    return(2^(v/2)*markroot(x^2-u,t,Y)))));
  error("Torsion pair fails to split in the unramified quartic field");
}
verifymarked(field,groups,blocks)=
{
  my(Y=Mod(y,polcyclo(5,y)),phi=1+Y+Y^4,r=2*phi-1,s=sqrt(-31+O(2^500)));
  if(valuation(s-1,2)<4,s=-s);
  if(valuation(s-1,2)<4,error("Dyadic coefficient place"));
  my(res=vector(16,i,Mod(Polrev(vector(4,j,bittest(i-1,j-1)),y),Y.mod)));
  my(pt=markpoint(blocks,r,phi,Y),co=u->markresidue(u,r,s));
  my(lead=co(field[1]),P=Pol(concat([lead],apply(co,field[2]))));
  my(nums=apply(c->Pol(apply(co,c[2]))*lead,groups),dens=apply(c->co(c[1]),groups));
  my(seeds=[[34821656413973059010966487738663547518680,29308555587039937154626195232511011353268],
            [26088161344382820133958748237805732977078,24826134821273971380790299366244953117918],
            [30523438943453733702463199254328687365438,42163350205948770216059418104416607789102]]);
  my(labels=apply(c->apply(v->v%256,c),seeds),flags=vector(3));
  my(valuations=[0,6,2],units=[3*Y^3+2*Y^2+2*Y+3,2*Y^3+2*Y^2+1,3*Y^3+Y^2+Y+3]);
  if(labels!=[[216,180],[182,222],[62,46]],error("Root labels"));
  for(j=1,3,
    my(z=markroot(P,seeds[j][1]+phi*seeds[j][2],Y),der=subst(deriv(P),x,z));
    my(v=vector(11,i,subst(nums[i],x,z)/(der*dens[i])));
    my(root=markhalf(z^2-4*v[11],res,Y),a=(z+root)/2);
    my(coeff=concat(vector(5,i,(a*v[i]-v[i+5])/root),[a,1]),value=coeff*pt);
    my(k=markval(value),unit=value/2^k);
    if(padicprec(lift(unit),2)<3||k!=valuations[j]||markval(unit-units[j])<2,
       error("Tate value or precision"));
    flags[j]=(k%2==0&&#select(t->markval(unit-t^2)>=2,res)>0);
  );
  if(flags!=[1,0,0],error("Dyadic pairing did not separate the marked prime"));
  1;
}

\\ Valuations of the known boundary at the odd bad primes.
oddval(a,p,e)=
{
  my(v=lift(a),u=polcoef(v,0,y),w=polcoef(v,1,y));
  \\ Only valuation comparisons below 32 occur. This cap also handles exact zeros.
  min(e*min(1000,valuation(u,p)),e*min(1000,valuation(w,p))+(e==2));
}
boundarycoords(field,product,r,s,scale)=
{
  my(fn=c->markresidue(c,r,s));
  my(P=Pol(concat([fn(field[1])],apply(fn,field[2]))),A=fn(field[1])*Pol(apply(fn,product[2])));
  my(B=deriv(P)*fn(product[1]),F=subst(P,x,scale*x));F/=pollead(F);
  my(z=Mod(scale*x,F),w=subst(A,x,z)/subst(B,x,z));
  [F,z,w];
}
boundarychar(F,values)=
{
  my(n=31,fs=Vec(F),tr=vector(n),m=#values,sums=vector(m),poly=vector(m+1));
  tr[1]=n;poly[1]=1;
  for(k=1,n-1,tr[k+1]=-k*fs[k+1]-sum(j=1,k-1,fs[j+1]*tr[k-j+1]));
  for(k=1,m,
    sums[k]=sum(j=0,n-1,polcoef(lift(values[k]),j)*tr[j+1]);
    poly[k+1]=-sum(i=1,k,poly[k-i+1]*sums[i])/k;
  );
  poly;
}
oddboundaryat(field,product,p,e,r,s,scale)=
{
  my(a=boundarycoords(field,product,r,s,scale),z=a[2],w=a[3]);
  my(value=(z^2-4*w)*if(p==3,3^6,if(p==5,5^5,1)),h=1);
  my(poly=boundarychar(a[1],vector(31,k,h*=value)));
  my(v=apply(c->oddval(c,p,e),poly));
  if(padicprec(poly,p)<10||vecmin(v)<0||v[32]!=if(p==3,2,0)||(p==3&&v[31]!=0),
     error("Boundary Newton polygon"));
  my(g=if(p==3,ffgen(y^2-y-1+Mod(0,3),'u),Mod(1,p)),q=if(p==3,9,p));
  my(red=c->Mod(truncate(polcoef(lift(c),0,y)),p)+
        if(p==3,g*lift(Mod(truncate(polcoef(lift(c),1,y)),p)),0));
  my(parts=factor(Pol(apply(red,poly))*g^0));
  for(i=1,matsize(parts)[1],my(h=parts[i,1],d=poldegree(h),a=polcoef(h,0));
    if(a==0,next);
    if(((-1)^d*a)^((q-1)/2)!=1,error("Nonsquare root of a residue factor")));
  if(p==3&&red(-poly[32]/(9*poly[31]))^4!=1,error("Exceptional residue at 3"));
  1;
}
verifyoddboundary(field,product)=
{
  my(base=bnfinit(x^4+13*x^2+81));
  if(base.cyc!=[6]||!bnfcertify(base),error("Class group of the biquadratic base"));
  my(u=Mod(y,y^2-y-1),r=2*u-1,s=r+(1+u)*O(3^700));
  for(i=1,11,s=(s-31/s)/2);
  if(valuation(lift(s^2+31),3)<690,error("Coefficient square root at 3"));
  for(i=0,1,oddboundaryat(field,product,3,1,r,(-1)^i*s,1/27));
  r=Mod(y,y^2-5);s=sqrt(-31+O(5^700));
  for(i=0,1,oddboundaryat(field,product,5,2,r,(-1)^i*s,1/125));
  r=sqrt(5+O(31^700));s=Mod(y,y^2+31);
  for(i=0,1,oddboundaryat(field,product,31,2,(-1)^i*r,s,1));
  1;
}

pairdyadicnorm(field,product,r,s)=
{
  my(data=boundarycoords(field,product,r,s,2),z=data[2],w=data[3]);
  my(a=2,b=z,terms=vector(62));
  for(k=1,62,terms[k]=b;my(nextterm=z*b-w*a);a=b;b=nextterm);
  my(cs=boundarychar(data[1],terms));
  my(c=Pol(apply(v->polcoef(lift(v),0,y),cs)),d=Pol(apply(v->polcoef(lift(v),1,y),cs)));
  c^2+c*d-d^2;
}
verifyboundaryconductor(field,product)=
{
  my(r=2*Mod(y,y^2-y-1)-1,s=sqrt(-31+O(2^9000)),N=640);
  my(C=pairdyadicnorm(field,product,r,s)*pairdyadicnorm(field,product,r,-s));
  if(padicprec(C,2)<N||valuation(C,2)<0||poldegree(C)!=248,error("Dyadic characteristic polynomial"));
  my(H=Pol(apply(v->lift(Mod(truncate(v),2^N)),Vec(C))),fac=factorpadic(H,2,N));
  my(hs=vector(matsize(fac)[1],i,liftall(fac[i,1])),G=prod(i=1,#hs,hs[i]),der=deriv(G),disc=0);
  if(#hs!=16||valuation(G-H,2)<N||poldegree(G)!=248,error("Dyadic lifted factors"));
  for(i=1,#hs,
    my(h=hs[i],n=poldegree(h));
    if(pollead(h)!=1||2*valuation(polresultant(h,der%h),2)>=n*N,error("Root separation"));
    my(nf=nfinit([h,[2]]),pr=idealprimedec(nf,2));
    if(#pr!=1||pr[1].e*pr[1].f!=n,error("Local pair field"));
    disc+=valuation(nf.disc,2);
  );
  if(disc!=288,error("Dyadic discriminant of the pair field"));
  1;
}
