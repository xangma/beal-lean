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

conic_factors(n,mode,u,v) = {
  my(two=1);
  if(mode==1,
    foreach(idealprimedec(n,2),pr,two*=rho_relative_symbol(n,pr,u,v,conicc,conicy));
    [two,conic_odd_real_sign(n,u,v),conic_content(n,u,v,dualalpha)],
    foreach(idealprimedec(n,2),pr,two*=rho_relative_symbol(n,pr,referencec,referencey,u,v));
    [two,1,conic_content(n,u,v,smallbeta)];
  );
};

conic_point_sign(n,mode,u,v) = {
  if(mode!=1 && mode!=2,error("Unknown conic"));
  my(target=if(mode==1,smallbeta,dualalpha),nx=rho_norm(u,v),r);
  if(!nx || !nfeltispower(n,nfeltdiv(n,nx,target),2,&r),error("Point fails its global norm equation"));
  my(factors=conic_factors(n,mode,u,v));print("Point factors ",factors);
  print("CASSELS-TATE SIGN ",vecprod(factors));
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
  reference_conductors(n);
  print("Verified the six exceptional valuations, both global norm symbols and the adjoint.");
  print("Verified the compact reference squareclasses ",rows," and both calibrations +1.");
  my(xi=Mod(x,n.pol),nu=2-3*(1+rootfive)/2);
  \\ t*(1+theta)^2 is the scalar twist t in either formula.
  foreach([3,8],offset,for(mode=1,2,
    my(t=xi+offset,test=conic_factors(n,mode,t*(1+nu),3*t));
    if(vecprod(test)!=1 || (offset==8 && test[3]!=-1),error("Wrong factors for a scalar twist"));
    print("Calibration ",mode," at xi+",offset," ",test);
  ));
  if(pointmode,conic_point_sign(n,pointmode,pointu,pointv));
  print("VERIFIED NORM CONIC REDUCTION");
};
iferr(conic_check(compactnf),failure,print(failure);quit(1));
