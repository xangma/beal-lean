\\ Run gp -q verify_single_frey_prime.gp. single_prime_test(p,h,q)
\\ checks the moving-prime criterion with h = ir modulo p.
fermat_log(p,x) = {
  if (x%p==0, error("Fermat quotient requires a unit"));
  (lift(Mod(x,p^2)^(p-1))-1)\p;
}

omitted_digit_test(p,beta) = {
  for (x=0,p-1,
    if (x!=1 && fermat_log(p,1-lift(Mod(x,p^2)^p))==beta, return(0)));
  1;
}

single_prime_test(p,h,q) = {
  if (!isprime(p) || p<5 || !isprime(q) || h%p==0, error("invalid prime or exponent"));
  if (q%p!=1, return(0));
  my(e=(q-1)\p, zeta=Mod(2,q)^e);
  if (zeta==1, return(0));
  my(beta=(h*fermat_log(p,q))%p, F=fermat_log(p,2));
  if (!omitted_digit_test(p,beta), return(0));
  if (!F, return(1));
  my(k=lift(-beta/Mod(F,p)), c=p*Mod(2,q)^k);
  for (j=1,p-1, if ((c*(1-zeta^j))^e==1, return(0)));
  1;
}

check_equal(label,actual,wanted) = {
  if (actual!=wanted, error(label," got ",actual," expected ",wanted));
}

check_models() = {
  \\ b, odd conductor prime, required conductor, and its odd minimal
  \\ discriminant valuation for y^2=x(x+1)(x+b).
  my(rows=[[4,3,24,2],[-4,5,40,2],[8,7,56,2],[-8,3,24,4],[-16,17,17,2],
           [32,31,62,2],[-256,257,514,2]]);
  foreach (rows,row,
    my(b=row[1],q=row[2],curve=ellinit([0,b+1,0,b,0]));
    my(m=ellminimalmodel(curve));
    check_equal([b,"conductor"],ellglobalred(curve)[1],row[3]);
    check_equal([b,"odd multiplicity"],valuation(m.disc,q),row[4]);
    if (row[3]==2*q,
      check_equal([b,"dyadic multiplicity"],valuation(m.disc,2),2*(valuation(b,2)-4));
      check_equal([b,"signs"],[ellap(curve,2),ellap(curve,q)],[1,kronecker(-1,q)])));
  print("exact conductors ", apply(v -> v[3],rows));
}

check_wieferich_lifts() = {
  my(p=1093,q=4373,r=7,h=7,delta=q^h*p^(r*p-1),b=1-delta);
  \\ At z=1, a=p the first binomial correction works past the
  \\ first nonzero digit at both primes. Use modular exponentiation.
  foreach ([p^(r*p+2),q^(h+2)],modulus,
    check_equal("two local lifts",Mod(b,modulus)^p,Mod(1-p*delta,modulus)));
  check_equal("linear-factor depths",[valuation(delta,p),valuation(delta,q)],[r*p-1,h]);
  check_equal("dyadic Wieferich digit",fermat_log(p,2),0);
  check_equal("outside Wieferich digit",fermat_log(p,b),0);
}

residue_log(p,q,x) = {
  my(e=(q-1)\p,g=Mod(2,q)^e,v=Mod(lift(x),q)^e);
  for (j=0,p-1, if (g^j==v, return(j)));
  error("undefined residue logarithm");
}

check_right_support() = {
  my(p=5,q=1061,g=Mod(2,q)^((q-1)\p),F=Mod(fermat_log(p,2),p));
  my(k=lift(-7*fermat_log(p,q)/F));
  my(permitted=Set(vector(p-1,j,(-k-residue_log(p,q,p*(1-g^j)))%p)));
  check_equal("permitted right characters",permitted,[1,2,4]);
  for (j=1,2,
    my(R=[3,19][j]);
    check_equal("nonzero digits",fermat_log(p,R)!=0 && residue_log(p,q,R)!=0,1);
    check_equal("matching right characters",residue_log(p,q,R),lift(fermat_log(p,R)/F)));
  p=1093; q=4373;
  check_equal("Wieferich right exponent",lift(-7*fermat_log(p,q)/Mod(fermat_log(p,3),p)),995);
  print("right characters modulo 5 ",permitted,"; necessary right exponent at 1093: 995");
}

run() = {
  check_models();
  check_wieferich_lifts();
  check_right_support();
  my(samples=[[5,7,1061,1,3],[7,11,701,6,2],[13,7,53,11,3],[1093,7,4373,1065,0]]);
  foreach (samples,v,
    my(p=v[1],h=v[2],q=v[3]);
    check_equal([p,h,q], [q%24,(h*fermat_log(p,q))%p,fermat_log(p,2),single_prime_test(p,h,q)],
                         [5,v[4],v[5],1]));
  \\ 461 and 1061 give the same omitted digit at 5. Only 1061 passes
  \\ the test on all four possible nontrivial fifth roots.
  foreach ([461,1061],q,
    check_equal("same omitted digit",7*fermat_log(5,q)%5,1);
    check_equal("fifth-power test on 2",Mod(2,q)^((q-1)\5)!=1,1));
  check_equal("joint controls",[single_prime_test(5,7,461),single_prime_test(5,7,1061)],[0,1]);
  print("moving-prime witnesses ",samples);
  print("PASS: conductors, Fermat quotients, both factor alternatives and Wieferich branch");
}

iferr(run(),err,print(err);quit(1));
quit(0);
