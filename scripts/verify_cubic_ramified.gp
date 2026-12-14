\\ Run with gp -q -f -s 128M scripts/verify_cubic_ramified.gp
{
  my(rows=[[8,73,108],[14,211,747],[20,421,1170],[32,151,5400],
           [38,1483,6327],[44,283,10044],[50,2551,1989],[56,103,23490]]);
  for(j=1,#rows,
    my(b=rows[j][1],m=rows[j][2],P=b^3-1,f=bnfinit(x^3-P,1));
    if(b%6!=2 || vecmax(factor(P)[,2])>2 || P%m || !isprime(m) || m<73,error("parameters"));
    if(f.no!=rows[j][3] || f.no%m==0 || bnfcertify(f,1)!=1,error("certificate"));
    print("b=",b,", P=",P,", m=",m,", certified h divides ",f.no)
  );
}
quit;
