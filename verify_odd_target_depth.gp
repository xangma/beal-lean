\\ uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("verify_odd_target_depth.gp")'
check(ok, message) = if(!ok, error(message));

\\ The other term has cube coefficient b. The positive target is s^label.
check_orientation(a, b, signed_u, v, s, label, residue, expected_types, lifted_u, lifted_v) = {
  my(pol = x^3-a^2*b, K = nfinit(pol), theta = Mod(x,pol));
  my(delta = a*signed_u + theta*v, target = s^label);
  check(polisirreducible(pol) && nfeltnorm(K,delta) == a^2*target, "actual principal norm");
  foreach([2,a/2], q,
    my(above = idealprimedec(K,q));
    check(#above == 1 && [above[1].e,above[1].f] == [3,1], "total ramification at a");
    check(idealval(K,delta,above[1]) == 2, "even coefficient-prime valuation");
  );
  my(above_target = idealprimedec(K,s));
  my(types = vecsort(apply(pr -> [pr.e,pr.f,idealval(K,delta,pr)],above_target)));
  check(types == expected_types, "full target-prime ideal support");
  foreach(above_target, pr,
    if(idealval(K,delta,pr), check(idealval(K,theta-residue,pr) > 0, "chosen first-degree prime"));
  );
  my(dyadic = idealprimedec(K,2)[1], alpha_approx = a*lifted_u + theta*lifted_v);
  check(nfislocalpower(K,dyadic,delta/s,2) && !nfislocalpower(K,dyadic,delta,2), "target multiplier at 2");
  check(nfislocalpower(K,dyadic,alpha_approx/delta,2), "same local class at lifted depth");
  print("Target ",s,"^",label,": (e,f,valuation) = ",types,", theta = ",residue," mod ",s,", dyadic class [",s,"]");
}

certificate() = {
  my(q=378569, a=2*q, odd1=13^5, seed2=5^11, even0=seed2-odd1);
  check(isprime(q) && gcd(odd1,seed2)==1 && even0==2^7*q && even0==a*4^3, "primitive seed");
  check(odd1==169*13^3 && odd1==13*169^2 && seed2==25*125^3 && seed2==5*3125^2, "four odd coefficients");

  check((odd1+a^7)%q == seed2%q && gcd(66,q)==1, "shared q-adic unit lift");
  foreach([3,5,13], pr, check(even0%pr && gcd(7,pr*(pr-1))==1, "local seventh root of even seed"));

  \\ One exact CRT instance of the family in the proof, with depth 28 and label 7.
  my(d=28, ratio=(odd1+2^d)/seed2, root=lift(sqrt(ratio+O(2^(d+5)))));
  my(t2=Mod(root,2^(d+1))^lift(Mod(1/33,2^d)), t=lift(chinese(t2,Mod(1,13*q^2))));
  my(odd2=(5*t^6)^11, even=odd2-odd1);
  check(odd2==25*(125*t^22)^3 && odd2==5*(3125*t^33)^2, "global odd powers and coefficients");
  check(even>0 && gcd(even,odd1)==1 && valuation(even,2)==d && valuation(even,q)==1, "deep primitive equality");
  my(unit=even/(2^27*a), modulus=2^16);
  my(u_odd=lift(Mod(unit,modulus)^lift(Mod(1/3,modulus))));
  my(root7=lift(Mod(even/2^d,modulus)^lift(Mod(1/7,modulus))));
  check(valuation(unit-u_odd^3,2)>=16 && valuation(even/2^d-root7^7,2)>=16, "simple unit roots for Hensel");
  my(u=2^9*u_odd);
  check_orientation(a,25,-4,125,13,5,9,[[1,1,0],[1,1,0],[1,1,5]],-u,125*t^22);
  check_orientation(a,169,4,13,5,11,1,[[1,1,11],[1,2,0]],u,13);
  print("Depths 7 and 28, both odd powers global, even multiplicity 1 at ",q);
}

certificate();
