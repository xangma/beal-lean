\\ The flag 1 certificate proves divisibility of the true class number.
\\ Run with gp -q -f -s 128M scripts/verify_cubic_pade_23.gp
default(strictargs,1);
{
  my(P=2^23-1, b=bnfinit(x^3-P,1));
  if(P!=47*178481 || !isprime(47) || !isprime(178481) || P%9!=4, error("radicand"));
  if(b.no!=105 || b.no%23==0, error("class number multiple"));
  if(bnfcertify(b,1)!=1, error("quotient certification failed"));
  print("PARI ",version(),". P = ",P," = 47 * 178481. Certified class number divides ",b.no,". No 23-torsion.");
}
quit;
