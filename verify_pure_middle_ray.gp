\\ Certified S-ray rank and the local kernel in Q(B^(1/R)).
\\ At the GP prompt use read("verify_pure_middle_ray.gp"), then
\\ pure_middle_ray(B,R,S). The three entries are the ray rank and the
\\ localization kernel dimensions for all virtual units and for ordinary units.
pure_middle_ray(base, r, s) = {
  if(type(base) != "t_INT" || !base || !isprime(r) || !isprime(s) ||
     r == s || min(r,s) < 3 || base % s != 0,
     error("Need distinct odd primes R,S and a nonzero integer B divisible by S"));
  my(rad = abs(base));
  foreach([2,s],q, rad /= q^(r*(valuation(rad,q)\r)));
  if(ispower(rad,r), error("B must give a field of degree R"));
  my(K = bnfinit('x^r-rad, 1));
  if(#nfcertify(K.nf) || bnfcertify(K) != 1, error("Uncertified field data"));
  my(ray_rank = #bnrinit(K, s^2, 0, s).cyc);

  \\ Compute localization independently, using the ordinary ideal classes.
  my(virtual = List(K.fu));
  for(i=1,#K.cyc,
    if(K.cyc[i] % s == 0,
      my(gen = K.gen[i], coprime = idealmul(K,gen,idealcoprime(K,gen,s)));
      my(principal = idealpow(K,coprime,K.cyc[i]));
      my(sol = bnfisprincipal(K,principal,1));
      if(sol[1] != 0*sol[1], error("Class relation failed"));
      listput(virtual,nfbasistoalg(K,sol[2]));
    );
  );
  my(local_units = idealstar(K,s^2,2));
  my(rows = select(j->local_units.cyc[j]%s == 0, [1..#local_units.cyc]));
  if(#rows != r, error("Local unit dimension mismatch"));
  my(logs = vector(#virtual,i,ideallog(K,virtual[i],local_units)));
  my(matrix_mod_s = matrix(#rows,#virtual,i,j,Mod(logs[j][rows[i]],s)));
  my(kernel_dim = #virtual - matrank(matrix_mod_s), unit_count = #K.fu);
  my(unit_kernel = unit_count - matrank(matrix_mod_s[,1..unit_count]));
  if(ray_rank != (r+1)/2 + kernel_dim, error("Ray and local dimensions disagree"));
  [ray_rank,kernel_dim,unit_kernel];
};

check_pure_middle_ray() = {
  my(cases = [[10,3,5,2,0,0], [115,3,5,3,1,1], [285,3,5,2,0,0],
              [3045,3,5,3,1,0], [6,5,3,3,0,0], [250,3,5,2,0,0]]);
  for(i=1,#cases,
    my(row = cases[i], got = pure_middle_ray(row[1],row[2],row[3]));
    if(got != row[4..6], error("Control failed",row));
  );
  if(pure_middle_ray(-80,3,5) != [2,0,0], error("Signed power scaling failed"));
  print("Seven certified ray-rank and independent localization comparisons passed");
};

check_pure_middle_ray();
