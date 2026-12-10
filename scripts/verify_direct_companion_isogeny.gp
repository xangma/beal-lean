\\ Complete small-height check, with all presentations deduplicated.
check_small_heights() = {
  my(cap=2^15, xs=List());
  for(a=2,sqrtnint(cap-1,3),
    my(w=a^3); while(w<cap,listput(xs,w);w*=a));
  my(powers=Set(Vec(xs)),pairs=0);
  for(i=1,#powers,for(j=1,i-1,
    my(x0=powers[i],y0=powers[j]);
    if(x0+y0<cap && gcd(x0,y0)==1,
      pairs++;
      if(setsearch(powers,x0+y0),error("primitive sum of three nonunit powers")))));
  print(#powers," distinct nonunit powers and ",pairs," eligible coprime pairs below ",cap,"; zero three-power sums.");
};

\\ Exact fields and actual j-invariants. No p-adic precision cutoffs.
signed_roots(T,S) = {
  my(du=core(S*(S+T)),dv=-core(S*(T-S)));
  my(su=sqrtint(S*(S+T)/du)/S,sv=sqrtint(S*(S-T)/dv)/S);
  my(K,u,v);
  if(du==1,
    K=nfinit(x^2-dv); u=su; v=sv*Mod(x,K.pol),
    my(comp=polcompositum(x^2-du,x^2-dv,1)[1]);
    K=nfinit(comp[1]); u=su*comp[2]; v=sv*comp[3]);
  if(u^2!=1+T/S || v^2!=1-T/S,error("normalized roots"));
  return([K,u,v]);
};

marked_j(u,v) = ellinit([0,-(1+u+v),0,u+v+u*v,-u*v]).j;

check_places(T,S,ell) = {
  my(data=signed_roots(T,S),K=data[1],u=data[2],v=data[3]);
  my(places=idealprimedec(K,ell), deg=poldegree(K.pol), d=valuation(T/S,ell));
  if(#places!=deg || d<=0 || (ell==2 && d<7),error("place or depth assumption"));
  my(counts=vector(2));
  forstep(signU=-1,1,2,
    forstep(signV=-1,1,2,
      my(j1=marked_j(signU*u,signV*v),j2=marked_j(signU*u,-signV*v));
      foreach(places,place,
        if(place.e!=1 || place.f!=1,error("nonsplit place"));
        my(depths=vecsort([nfeltval(K,j1,place),nfeltval(K,j2,place)]));
        my(depthU=nfeltval(K,signU*u-1,place));
        if(ell==2,
          if(depthU>=2,
            if(depths!=[12-2*d,6],error("dyadic change of type")),
            if(depths!=[10-2*d,12-2*d],error("two dyadic mixed types"))),
          if(depthU>0,
            if(depths[1]!=-2*d || depths[2]<0,error("odd change of type")),
            if(depths!=[-2*d,-2*d],error("two odd mixed types"))));
        if(depths[1]<0 && depths[2]>=0,counts[(signU+3)/2]++);
      );
    );
  );
  if(deg==4 && counts!=[deg,deg],error("missing biquadratic sign orbit"));
  print("T=",T,", S=",S,", prime=",ell,", depth=",d,", degree=",deg,", mismatches for u=(-,+): ",counts);
  return(counts);
};

check_small_heights();

\\ Same primitive sum on both charts. The omitted power has depth one at 37.
{
  my(X=5^7,H=2^17,Y=H-X);
  if(X<=Y || gcd(X,Y)!=1 || valuation(Y,37)!=1,error("two-power control"));
  check_places(X,Y,5);
  check_places(H,X-Y,2);
}

\\ The same designated power 12^7 on differently placed ordinary sums.
\\ One rational sign is mixed at its only odd prime on every place.
{
  my(T=12^7,m=6283,n=1909);
  if(T!=m^2-n^2 || T<=n^2 || gcd(T,n)!=1 || ispower(m^2)!=2 || ispower(n^2)!=2,
     error("summand control"));
  if(check_places(T,n^2,3)!=[0,4] || check_places(T,n^2,2)!=[4,0],
     error("summand exceptional sign"));
}
{
  my(T=12^7,m=4235,n=139,X=m^2,Y=X-2*n^2);
  if(T!=X+Y || gcd(X,Y)!=1 || Y<=1 || ispower(X)!=2 || ispower(Y),
     error("height control"));
  if(check_places(T,2*n^2,3)!=[4,0] || check_places(T,2*n^2,2)!=[0,4],
     error("height exceptional sign"));
}
