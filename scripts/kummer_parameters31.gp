\\ Run with gp -fq kummer_parameters31.gp. The sign twist at 433 is nonsquare.
verifykummer31() =
{
  my(p=31, ell=433, q=ell^2, phi=Mod(Mod(1,ell)*x,x^2-x-1));
  my(root=znprimroot(ell), candidates=List(), joint=List());
  my(unit=Mod(y,y^2-y-1), delta=3*(2*unit-1));
  if((-5+delta)/(-5-delta)!=-unit^(-4), error("Cross ratio of the two nodes"));
  if(!isprime(ell) || kronecker(5,ell)!=-1 || ell%p!=p-1 ||
      phi^((q-1)/p)!=11*phi+258 || phi^((q-1)/p)==1, error("Residue field at 433"));
  for(s=1,ell-2,
    my(a=Mod(s^3,ell), b=Mod(s^2,ell));
    my(f=hyperellcharpoly(x^6+10*b*x^3+12*a*x+5*b^2), d=polcoef(f,2));
    if(polcoef(f,3) || (1+q-d)%p^2==0, error("Full 31-torsion at a smooth fibre"));
    if((1+q-d)%p==0,
      listput(candidates,s);
      my(h=hyperellcharpoly((x^2-5*b^2)^3-27*a^3*(2*x+5*b)));
      my(c=-polcoef(h,3), e=polcoef(h,2));
      if((2*e-c^2-4)%p==0 && (e^2-2*ell*c^2+2*q-6)%p==0, listput(joint,s))));
  if(Vec(candidates)!=[109,165,167,176,298,315,326,331,368,370,431] ||
      Vec(joint)!=[315], error("Smooth parameter comparison"));
  for(j=0,5,
    my(t=ellap(ellinit([0,root^j]),ell));
    if(((ell+1)^2-t^2)%p==0, error("Companion elliptic curve on cubic base axis")));
  my(fermat(z)=(lift(Mod(z,p^2)^(p-1))-1)/p);
  if([fermat(3),fermat(5),fermat(199)]!=[17,9,18] || (199^2-199-1)%961,
    error("Fermat quotients"));
  my(squares=Set(vector(30,i,i^2%p)), powers=select(u->!setsearch(squares,u),[1..30]));
  if(25*17%p!=p-9 || !setsearch(squares,25) || #powers!=15,
    error("Polarized coefficient and norm at 31"));
  print("At 433 only s=315 passes both ordinary trace comparisons. No fibre with both bases nonzero and good reduction has full plus 31-torsion.");
  print("phi is not a 31st power at 433. At 31, simultaneous unit splitting requires the square exponent 25.");
}

verify683() =
{
  my(l=683, p=31, smooth=0);
  if(!isprime(l) || kronecker(5,l)!=-1 || l%p!=1 || l%3!=2, error("Prime 683"));
  for(s=1,l-2,
    my(a=Mod(s^3,l), b=Mod(s^2,l), f=hyperellcharpoly(x^6+10*b*x^3+12*a*x+5*b^2));
    if(polcoef(f,3),error("Inert plus trace"));
    if((1+l^2-polcoef(f,2))%p==0,
      my(h=hyperellcharpoly((x^2-5*b^2)^3-27*a^3*(2*x+5*b)));
      my(c=-polcoef(h,3), e=polcoef(h,2));
      if((2*e-c^2-4)%p==0 && (e^2-2*l*c^2+2*l^2-6)%p==0, smooth++)));
  my(us=select(u->Mod(5*3^u,l)^((l-1)/p)==1,[1..30]));
  if(smooth || us!=[17],error("Forced cusp or separating exponent at 683"));
  print("Every joint parameter is cuspidal modulo 683. Exactly the field for u=17 splits there.");
}

verifyperiods() =
{
  my(node=Mod(y,y^2+y-1), h=node^2-2*node+5, phi=node+1);
  my(slope=10*node^3-24*node+10, k=slope/(4*(2*node+1)^2*h^3));
  if(slope!=-4*node || k/conj(k)!=-phi^4 || norm(k)!=-1/(3^6*5^5),
    error("Leading terms of the two diagonal periods"));
  my(p=31, ell=683, g=Mod(5,ell), us=select(u->kronecker(u,p)==-1,[1..30]));
  if(znorder(g)!=682 || g^(20*22)!=Mod(3,ell)^22 || lift(g^110)!=571 ||
      vector(3,j,select(u->kronecker(20*u+1,p)==[0,1,-1][j],us))!=
      [[17],[6,11,21,22,24,26,27],[3,12,13,15,23,29,30]],
    error("Squareclasses at 683"));
  if(lift(Mod(4*397*18,p))!=2 || (6*17+5*9)%p!=23 ||
      kronecker(17*17+9,p)!=1 || kronecker(-4,p)!=-1,
    error("Incompatible squareclasses at 31"));
  my(signs(t,d)=vecsort([kronecker(t+d,p),kronecker(t-d,p)]));
  for(i=1,#us,
    my(pair=signs(17*us[i]+9,36));
    if(!#select(z->signs(6*z+23,2)==pair,[0..30]), error("No local witness for u=",us[i])));
  print("A^22=571 modulo 683 and A^30=32 modulo 961 are jointly excluded.");
}
iferr(verifykummer31(); verify683(); verifyperiods(), err, print(err); quit(1));
