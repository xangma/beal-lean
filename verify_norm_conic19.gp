\\ For a unit at an odd good place the Frobenius sign is its residue symbol.
conic_content(n,u,v,character) = {
  my(f=idealfactor(n,idealadd(n,u,v)),signum=1);
  for(i=1,matsize(f)[1],
    my(pr=f[i,1],unit);
    if(f[i,2]%2 && !setsearch([2,3,5,19],pr.p),
      if(nfeltval(n,character,pr,&unit)%2,error("Ramified content character"));
      if(!issquare(nfmodpr(n,unit,pr)),signum=-signum);
    );
  );signum;
};

\\ When the norm is locally square, Tr(x)+2*sqrt(Nx) represents x up to squares.
\\ At odd primes one residue digit and the choice of sign suffice.
conic_odd_scalar(n,pr,tr,nx) = {
  my(h=nfeltval(n,nx,pr));if(h%2,error("Odd scalar norm valuation"));h=h/2;
  if(tr && nfeltval(n,tr,pr)<h,return(tr));
  if(nfeltval(n,pr[2],pr)!=1,error("Expected a uniformizer"));
  my(scale=nfbasistoalg(n,nfeltpow(n,pr[2],h)),mp=nfmodprinit(n,pr));
  my(root=sqrt(nfmodpr(n,nx/scale^2,mp)),digit=nfbasistoalg(n,nfmodprlift(n,root,mp)));
  my(s=tr+2*scale*digit);
  if(!s || nfeltval(n,s,pr)>h,s=tr-2*scale*digit);
  if(nfeltval(n,s,pr)!=h,error("Indeterminate odd scalar class"));s;
};

conic_odd_real_sign(n,u,v) = {
  my(tr=2*u+v,nx=rho_norm(u,v),out=1);
  foreach([3,5,19],p,foreach(idealprimedec(n,p),pr,
    out*=nfhilbert(n,conic_odd_scalar(n,pr,tr,nx),dualalpha,pr);
  ));
  my(a=nfeltsign(n,dualalpha),t=nfeltsign(n,tr));
  for(i=1,#a,if(a[i]<0 && t[i]<0,out=-out));out;
};

conic_switched_factors(n,u,v) = {
  my(k=-3*(1+5*(1+rootfive)/2),eps=conicepsilon,nv=u^2-eps*v^2);
  if(!nv,error("The switched argument must be nonzero"));
  my(a=2*referencec+referencey,b=2*switchroot,nx=a^2-eps*b^2,two=1,odd=1);
  foreach(idealprimedec(n,2),pr,two*=rho_symbol_with_norms(n,pr,a,b,u,v,nx,nv));
  foreach([3,5,19],p,foreach(idealprimedec(n,p),pr,
    \\ Either u+v*sqrt(eps) or its conjugate has minimal valuation.
    my(s=if(v,conic_odd_scalar(n,pr,u,eps*v^2/4),u));
    odd*=nfhilbert(n,k,s,pr);
  ));
  my(ks=nfeltsign(n,k),ns=nfeltsign(n,nv),us=nfeltsign(n,u));
  for(i=1,#ks,if(ks[i]<0,
    if(ns[i]<=0,error("Switched norm fails the real scalar test"));
    if(us[i]<0,odd=-odd);
  ));
  [two,odd,conic_content(n,u,v,k)];
};

conic_switched_check(n) = {
  my(eps=conicepsilon,h=switchroot,d=rho_norm(referencec,referencey)/eps);
  my(k=-3*(1+5*(1+rootfive)/2),a=2*referencec+referencey,b=2*h);
  if(denominator(nfalgtobasis(n,eps))!=1 || nfeltnorm(n,eps)!=1 || vecmin(nfeltsign(n,eps))!=1 ||
     !nfeltispower(n,nfeltdiv(n,eps,smallbeta),2),error("Incorrect unit representative of beta"));
  if(denominator(nfalgtobasis(n,h))!=1 || denominator(nfalgtobasis(n,(h^2-d)/16))!=1,
     error("Incorrect dyadic square-root congruence"));
  foreach(idealprimedec(n,2),pr,
    if(nfeltval(n,h,pr)!=0 || nfeltval(n,a,pr)!=0 || nfeltval(n,referencey,pr)!=0 ||
       !nfislocalpower(n,pr,(a^2-eps*b^2)*k,2),
       error("Incorrect switched dyadic reference"));
  );
  print("Verified the switched reference at all six dyadic primes.");
};

conic_factors(n,mode,u,v) = {
  if(mode==3,return(conic_switched_factors(n,u,v)));
  my(two=1);
  if(mode==1,
    foreach(idealprimedec(n,2),pr,two*=rho_relative_symbol(n,pr,u,v,conicc,conicy));
    [two,conic_odd_real_sign(n,u,v),conic_content(n,u,v,dualalpha)],
    foreach(idealprimedec(n,2),pr,two*=rho_relative_symbol(n,pr,referencec,referencey,u,v));
    [two,1,conic_content(n,u,v,smallbeta)];
  );
};

conic_point_sign(n,mode,u,v) = {
  if(mode<1 || mode>3,error("Unknown conic"));
  my(target=if(mode==1,smallbeta,dualalpha),nx=if(mode==3,u^2-conicepsilon*v^2,rho_norm(u,v)),r);
  if(!nx || !nfeltispower(n,nfeltdiv(n,nx,target),2,&r),error("Point fails its global norm equation"));
  my(factors=conic_factors(n,mode,u,v));print("Point factors ",factors);
  print("CASSELS-TATE SIGN ",vecprod(factors));
};

conic_slope_residues(n,f) = {
  my(q=select(pr->pr.e==6 && pr.f==1,idealprimedec(f,19)));
  if(#q!=1,error("Expected one subfield prime with e=6 and f=1"));
  \\ The two-generator representation q=(19,a) identifies its extensions to E.
  my(a=subst(lift(nfbasistoalg(f,q[1][2])),x,conicfy),over_q=List(),all19=List());
  foreach(idealprimedec(n,19),pr,if(pr.f==1,
    my(res=lift(-polcoeff(minpoly(nfmodpr(n,conicepsilon,pr),'t),0)),v=nfeltval(n,dualalpha,pr));
    listput(all19,[pr.e,res,nfeltval(n,conicepsilon-res,pr),v]);
    if(nfeltval(n,a,pr)>0,
      if(pr.e!=6,error("Wrong ramification above the subfield prime"));
      listput(over_q,[lift(-polcoeff(minpoly(nfmodpr(n,Mod(x,n.pol),pr),'t),0)),v,res]);
    );
  ));
  if(vecsort(Vec(over_q))!=[[6,0,7],[8,1,5],[8,1,6]],error("Incorrect residues above the same prime"));
  my(needed=[[6,5,1,1],[6,6,1,0],[6,6,2,1],[2,11,1,1]]);
  if(#setminus(Set(needed),Set(Vec(all19))),error("Incorrect order of vanishing at 19"));
  print("Verified the residues at 19 and the fourth-order condition at epsilon = 6.");
};

conic_subfields(n) = {
  my(k=-3*(1+5*(1+rootfive)/2));
  if(minpoly(conicfy)!=conicfpol || poldegree(conicfpol)!=18,error("Incorrect cubic base field"));
  my(localtypes=(nf)->vecsort(apply(pr->[pr.e,pr.f],idealprimedec(nf,3))));
  my(f=nfinit(conicfpol));
  if(localtypes(f)!=[[1,2],[2,4],[2,4]] ||
     localtypes(n)!=concat(vector(3,i,[1,2]),vector(6,i,[2,4])),error("Incorrect splitting above 3"));
  conic_slope_residues(n,f);
  if(!nfeltispower(n,smallkappa/k,2),error("Incorrect scalar squareclass"));
  my(models=[[n.pol,[1,2,18,54]]]);
  foreach([[smallkappa,smallkappapoly,[1,2,4,18,36,54,108]],
           [smallbeta,smallbetapoly,[1,2,18,54,108]]],item,
    my(p=Polrev(item[2]));
    if(minpoly(item[1])!=p || poldegree(p)!=54,error("Incorrect quadratic extension equation"));
    my(g=subst(p,x,x^2));if(!polisirreducible(g),error("Expected degree 108"));
    models=concat(models,[[g,item[3]]]);
  );
  foreach(models,m,
    my(degrees=vecsort(apply(poldegree,nfsubfields(m[1],0,1))));
    if(degrees!=m[2],error("Incorrect or repeated subfield degree: ",degrees));
    print("Verified subfield degrees ",degrees);
  );
};

\\ For each root modulo the relative discriminant, return a maximal order
\\ as four columns in (1,i,j,ij) and the four coefficient ideals.
conic_quaternion_orders(n,eps,d) = {
  my(f=idealfactor(n,d),J=idealfactorback(n,f[,1],apply(v->v\2,f[,2])));
  my(D=idealdiv(n,d,idealpow(n,J,2)),primes=idealfactor(n,D),count=matsize(primes)[1]);
  if(vecsort(vector(count,i,idealnorm(n,primes[i,1])))!=[9,9,9,19] ||
     Vec(primes[,2])!=[1,1,1,1] || denominator(nfalgtobasis(n,eps))!=1 || nfeltnorm(n,eps)!=1,
     error("Wrong quaternion level or unit"));
  my(roots=vector(count,i,my(m=nfmodprinit(n,primes[i,1]));nfmodprlift(n,sqrt(nfmodpr(n,eps,m)),m)));
  my(ideals=[1,idealinv(n,J),J,1],orders=List(),diagonal=matdiagonal([2,2*d,2*eps,-2*d*eps]));
  for(mask=0,2^count-1,
    my(r=nfbasistoalg(n,idealchinese(n,primes,vector(count,i,(-1)^bittest(mask,i-1)*roots[i]))));
    if(denominator(idealdiv(n,r^2-eps,D))!=1,error("Invalid quaternion congruence"));
    my(basis=[1,-57/2,0,-r/2; 0,1/2,-r/d,57*r/(2*d); 0,0,0,1/2; 0,0,1/d,-57/(2*d)]);
    if(matdet(basis~*diagonal*basis)!=-eps^2,error("Wrong reduced trace determinant"));
    listput(orders,[r,basis,ideals]);
  );
  print("Verified 16 quaternion maximal orders of index 13851 over the crossed-product order.");
  Vec(orders);
};

conic_check(n) = {
  my(k=-3*(1+5*(1+rootfive)/2),a=nfalgtobasis(n,dualalpha),f=idealfactor(n,a),odd=List());
  if(denominator(a)!=1 || vecmin(nfeltsign(n,smallbeta))!=1,error("Invalid integral or real input"));
  for(i=1,matsize(f)[1],if(f[i,2]%2,listput(odd,f[i,1].p)));
  if(vecsort(Vec(odd))!=[3,3,19,19,19,19],error("Wrong odd-valuation support"));
  foreach([3,5,19],p,foreach(idealprimedec(n,p),pr,
    if(nfhilbert(n,k,a,pr)!=1 || !nfislocalpower(n,pr,smallbeta,2),error("Odd norm obstruction"));
  ));
  my(ak=nfeltsign(n,k),aa=nfeltsign(n,a));
  for(i=1,#ak,if(ak[i]<0 && aa[i]<0,error("Real norm obstruction")));
  my(d=Mod(Polrev(adjratio),n.pol)/Mod(deriv(n.pol),n.pol),nr=rho_norm(conicc,conicy));
  my(rows=reference_verify(n,referencec,referencey),pos=1,neg=1);
  foreach(idealprimedec(n,2),pr,
    if(!nfislocalpower(n,pr,d,2) || !nfislocalpower(n,pr,nr*dualalpha,2),error("Wrong dyadic adjoint or norm"));
    if(nfeltval(n,nr,pr)!=0 || rho_symbol(n,pr,dualalpha,smallbeta)!=1,error("Dyadic norm obstruction"));
    pos*=rho_relative_symbol(n,pr,referencec,referencey,conicc,conicy);
    neg*=rho_relative_symbol(n,pr,referencec+referencey,-referencey,conicc,conicy);
  );
  if(pos!=1 || neg!=1,error("Wrong conic reference sign"));
  conic_quaternion_orders(n,conicepsilon,9-12*(1+rootfive)/2);
  reference_conductors(n);
  conic_switched_check(n);
  print("Verified the six exceptional valuations, both global norm symbols and the adjoint.");
  print("Verified the compact reference squareclasses ",rows," and both calibrations +1.");
  my(xi=Mod(x,n.pol),nu=2-3*(1+rootfive)/2);
  \\ t*(1+theta)^2 is the scalar twist t in either formula.
  foreach([3,8],offset,for(mode=1,2,
    my(t=xi+offset,test=conic_factors(n,mode,t*(1+nu),3*t));
    if(vecprod(test)!=1 || (offset==8 && test[3]!=-1),error("Wrong factors for a scalar twist"));
    print("Calibration ",mode," at xi+",offset," ",test);
  ));
  \\ In the switched algebra t*(1+sqrt(epsilon))^2 has the base squareclass t.
  foreach([3,8],offset,
    my(t=xi+offset,test=conic_switched_factors(n,t*(1+conicepsilon),2*t));
    if(test!=if(offset==3,[1,-1,-1],[-1,-1,1]),error("Wrong switched scalar-twist factors"));
    print("Calibration 3 at xi+",offset," ",test);
  );
  if(checksubfields,conic_subfields(n));
  if(pointmode,conic_point_sign(n,pointmode,pointu,pointv));
  print("VERIFIED NORM CONIC REDUCTION");
};
iferr(conic_check(compactnf),failure,print(failure);quit(1));
