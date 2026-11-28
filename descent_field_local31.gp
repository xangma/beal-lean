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
