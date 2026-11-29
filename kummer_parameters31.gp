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
iferr(verifykummer31(), err, print(err); quit(1));
