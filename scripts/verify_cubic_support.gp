\\ Run with gp -q -f verify_cubic_support.gp.
\\ Certification with flag 1 proves the true class group is a quotient.
default(parisizemax, 350000000);

odd_class_quotient(d, expected) = {
  my(K = bnfinit(x^3-d, 1));
  if(K.no != expected || expected % 2 == 0 || bnfcertify(K, 1) != 1,
    error("Uncertified odd class number at ", d));
  print("For radicand ", d, " the class number divides ", expected);
};

verify() = {
  my(a = 1101164757617, b = 138191, c = 82, q = 41);
  my(h = c^19, gap = h-a^3-b^7, n = b*c);
  if(!isprime(a) || !isprime(b) || !isprime(q) || c != 2*q ||
    gcd(a,b*c) != 1 || gcd(b,c) != 1, error("Bases"));
  if(h < 2^80 || 3*a^3 < h || 3*a^3 > 2*h ||
    3*b^7 < h || 3*b^7 > 2*h || gap <= 0 || 300*gap >= h, error("Sizes"));
  if(a % q != 2 || a % 5 != 2 || b % 3 != 2 || a % 3 != 2 ||
    gcd(a*(a-1), q*(q-1)/8) != 1, error("Odd character orders"));
  if(gap % (3*2^19*q) != 0 || gcd(a,h-b^7) != 1, error("Local intersection"));
  if(n != 11331662 || n % 9 != 5 || 4*n != 8*5665831 ||
    5665831 % 9 != 7 || c % 9 != 1 || b % 3 != 2 || q % 3 != 2 ||
    ellrootno(ellinit([0,0,0,0,-432*n^2])) != 1, error("Cubic twist"));
  odd_class_quotient(5665831, 3);

  my(p = 17, l = 521, expected = [27,243; 27,27]);
  if(!isprime(p) || !isprime(l) || p%9 != 8 || l%9 != 8, error("Inert primes"));
  for(i=1,2, for(j=1,2,
    n = p^i*l^j;
    if(ellrootno(ellinit([0,0,0,0,-432*n^2])) != 1 ||
      (4*n)%9 == 1 || (4*n)%9 == 8, error("Residue pair ", [i,j]));
    odd_class_quotient(4*n, expected[i,j])
  ));
  print("Verified the balanced control and all four exponent residue pairs.");
};

iferr(verify(), E, print(E); quit(1));
quit(0);
