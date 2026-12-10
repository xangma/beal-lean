\\ Finite squareclass tests. a need not be a norm to compute these linear bits.
variable_probes(n) = {
  my(xi=Mod(x,n.pol),phi=(1+rootfive)/2,one=nfalgtobasis(n,1),ph=nfalgtobasis(n,phi),two=vector(3),at19=List());
  foreach(idealprimedec(n,2),pr,if(pr.e==8,
    my(tags=select(i->nfeltval(n,xi-[0,phi,1+phi][i],pr)>0,[1..3]));
    my(e=pr.e,m=idealpow(n,pr,2*e+1),bid=idealstar(n,m,2),unit,v=nfeltval(n,pr[2],pr,&unit));
    if(#tags!=1 || v!=1,error("Wrong octic field"));
    my(t=nfeltdiv(n,unit,pr[2]),ch=apply(c->norm_character(n,pr,bid,small_unit(n,pr,m,c),t,one,ph),[-1,ph]));
    two[tags[1]]=[pr,bid,ch];
  ));
  foreach(idealprimedec(n,19),pr,if(nfeltval(n,rootfive+9,pr)>0,
    if(nfeltval(n,xi-6,pr)>0,listput(at19,[pr,-1]));
    if(nfeltval(n,xi-8,pr)>0,listput(at19,[pr,xi-8]));
  ));
  my(rational=select(pr->pr.e==1,Vec(idealprimedec(n,3))));
  my(p0=select(pr->nfeltval(n,conicepsilon-1,pr)>0,rational),p1=select(pr->nfeltval(n,xi-1-2*phi,pr)>0,rational));
  if(#rational!=3 || #p0!=1 || #p1!=1 || p0[1]==p1[1] || #at19!=3 || vecmin(apply(z->type(z)=="t_VEC",two))!=1,error("Incomplete test places"));
  [two,Vec(at19),[p0[1],p1[1]],rational];
};

variable_word(n,ctx,a) = {
  my(signs=vector(3,i,my(row=ctx[1][i],w=local_word(n,row[1],row[2],a));apply(c->hammingweight(bitand(c,w))%2,row[3])));
  my(word=0);
  for(i=2,3,for(j=1,2,if(signs[1][j]!=signs[i][j],word+=2^(2*(i-2)+j-1))));
  my(s=1);foreach(ctx[2],row,s*=nfhilbert(n,a,row[2],row[1]));if(s<0,word+=16);
  if((nfeltval(n,a,ctx[3][1])+nfeltval(n,a,ctx[3][2]))%2,word+=32);
  word;
};

variable_rational_parity(n,ctx,a) = apply(pr->nfeltval(n,a,pr)%2,ctx[4]);

variable_check(n) = {
  my(ctx=variable_probes(n),a=dualalpha,u=change_of_basis(n,certbasis));
  my(t3=variable_rational_parity(n,ctx,a),t=Mod(x+3,n.pol),square=rho_norm(t,0));
  if(variable_word(n,ctx,a)!=32 || vecsum(t3)!=2 || nfeltval(n,a,ctx[3][1])%2 ||
     !(nfeltval(n,a,ctx[3][2])%2) || variable_word(n,ctx,conicepsilon)!=0 || variable_word(n,ctx,square)!=0,
     error("Wrong variable coefficient calibration"));
  my(pc=ctx[3][1],dec=Vec(idealprimedec(n,3)),i=select(j->dec[j]==pc,[1..#dec]));
  if(#i!=1 || pc.e!=1 || pc.f!=2 || nfeltval(n,Mod(x-1,n.pol),pc)<=0 || nfeltval(n,-3*(1+5*(1+rootfive)/2),pc)%2!=1,
     error("Incorrect distinguished ramified prime"));
  print("VARIABLE P0 ",587+#idealprimedec(n,2)+i[1]-1);
  print("VARIABLE ROWS ",apply(row->variable_word(n,ctx,u*Col(row)),certelements));
  if(variablepoint,
    my(norm=rho_norm(variableu,variablev));if(!norm,error("Zero norm"));
    my(f=idealfactor(n,norm));
    for(j=1,matsize(f)[1],if(f[j,2]%2 && !setsearch([2,3,5,19],f[j,1].p),error("Odd valuation at a good prime")));
    if(variable_word(n,ctx,norm*denominator(nfalgtobasis(n,norm))^2)!=32,error("Variable norm has the wrong six bits"));
    my(factors=conic_factors(n,2,variableu,variablev));
    print("VARIABLE PAIRING FACTORS ",factors);print("VARIABLE CASSELS-TATE SIGN ",vecprod(factors));
  );
  print("VERIFIED VARIABLE COEFFICIENT");
};
iferr(variable_check(compactnf),failure,print(failure);quit(1));
