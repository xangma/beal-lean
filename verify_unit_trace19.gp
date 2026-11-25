trace_residue(n,a,red)=lift(-polcoeff(minpoly(nfmodpr(n,a,red),'z),0));
trace_check(n)={
  my(u=change_of_basis(n,certbasis), ep=u*Col(ordinaryunit), kap=u*Col(unitkapcoords));
  my(phi=nfbasistoalg(n,u[,2]), d=9-12*phi, roots=List(), f=idealfactor(n,d));
  if(phi^2!=phi+1 || !nfeltispower(n,nfeltdiv(n,d,kap),2),error("Wrong norm discriminant"));
  my(P=select(pr->nfeltval(n,d,pr)%2,Vec(f[,1])), rel=idealfactorback(n,P,vector(#P,i,1)~));
  if(#P!=4 || idealnorm(n,rel)!=13851,error("Wrong squarefree norm discriminant"));
  my(B=u*Mat(apply(Col,tracebasis)), C=u*Mat(apply(Col,tracecosets)));
  if(idealnorm(n,rel)!=abs(matdet(B)),error("Wrong lattice determinant"));
  foreach(P,pr,for(i=1,54,if(nfeltval(n,B[,i],pr)<1,error("Wrong trace lattice"))));
  for(i=1,8,
    my(t=C[,i], v=nfeltmul(n,t,t)-4*ep);
    foreach(P,pr,if(nfeltval(n,v,pr)<1,error("Wrong trace coset")));
    for(j=1,i-1,foreach([-1,1],s,
      if(vecmin(apply(pr->nfeltval(n,t+s*C[,j],pr),P))>=1,error("Repeated trace coset"))));
  );
  foreach(traceprobes,rec,
    my(p=rec[1], found=0);
    foreach(idealprimedec(n,p,1),pr,
      my(red=nfmodprinit(n,pr));
      if(trace_residue(n,ep,red)!=rec[2] || trace_residue(n,d,red)!=rec[3],next);
      my(r=vector(54,i,trace_residue(n,matid(54)[,i],red)));
      if(lift(Mod(r*B,p))==rec[4..57] && lift(Mod(r*C,p))==rec[58..65],found=1;break);
    );
    if(!found,error("Wrong exact residue probe at ",p));
  );
  print("VERIFIED TRACE LATTICE AND PROBES");
};
iferr(trace_check(compactnf),failure,print(failure);quit(1));
