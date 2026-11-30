\\ Run with gp -q verify_whole_frey_spaces.gp. All matrices are over Q.
default(parisizemax, 268435456);

check_equal(label, actual, wanted) = {
  if (actual != wanted, error(label, " got ", actual, " expected ", wanted));
}

\\ Each row describes an entire U_q eigenspace. At even N the zero in
\\ column 2 omits the odd-level condition T_2^2 = 9 modulo lambda.
determinant_row(N, q, sign, wanted) = {
  my(space = mfinit([N,2], 0), dim = mfdim(space), id = matid(dim));
  my(hecke = mfheckemat(space, [q,2,3]), basis = matker(hecke[1]-sign*id));
  my(k = matsize(basis)[2], row = [k]);
  if (k,
    my(T2 = matinverseimage(basis, hecke[2]*basis));
    my(T3 = matinverseimage(basis, hecke[3]*basis), Iden = matid(k));
    row = concat([k, if(N%2, abs(matdet(T2^2-9*Iden)), 0)],
                 apply(t -> abs(matdet(T3-t*Iden)), [-4,0,4]));
    my(indices = if(sign == 1, [4], [3,5]));
    for (j=1, #indices,
      check_equal("forbidden gcd", 1152 % gcd(row[2], row[indices[j]]), 0));
  );
  check_equal([N,sign], row, wanted);
  print([N,sign,row]);
}

check_operators() = {
  my(level23 = mfinit([23,2],0), id = matid(2));
  my(H = mfheckemat(level23,[2,3,5,23]));
  check_equal("23 dimension", mfdim(level23), 2);
  check_equal("23 operators", [H[4], H[2]^2, H[2]+2*H[1]+id, H[3]],
                              [id, 5*id, 0*id, 2*H[1]]);
  my(level46 = mfinit([46,2],0));
  check_equal("46 dimension", mfdim(level46), 1);
  check_equal("46 eigenvalues", apply(T -> T[1,1], mfheckemat(level46,[2,3,5,23])),
                                [-1,0,4,1]);

  my(level62 = mfinit([62,2],0));
  H = mfheckemat(level62,[2,3,5,31,127]);
  my(proj = (matid(mfdim(level62))-H[4])/2);
  check_equal("62 negative eigenspace", [trace(proj),H[1]*proj,H[2]*proj,H[3]*proj,H[5]*proj],
                                        [1,proj,0*proj,-2*proj,-8*proj]);
  my(level254 = mfinit([254,2],0));
  H = mfheckemat(level254,[2,3,5,31,127]);
  id = matid(mfdim(level254));
  proj = (id-H[1])*(id-H[5])/4;
  check_equal("254 double-negative eigenspace", [trace(proj),H[2]*proj,H[3]*proj,H[4]*proj],
                                                [1,0*proj,-proj,-10*proj]);
}

\\ Each entry gives level, its odd prime, U_q sign, common sign at 2,
\\ common values at 3 and 5, and a possible residual prime.
\\ A residual prime of zero represents every prime >= 5.
possible_rows(N,q) = {
  my(space = mfinit([N,2],0), id = matid(mfdim(space)));
  my(H = mfheckemat(space,[q,2,3,5]), rows = List());
  if (N%2, check_equal([N,"good at 2"], abs(matdet(H[2]^2-id)), 1));
  forstep(sign=-1,1,2, forstep(dyadic=-1,1,2,
    my(projector = id+sign*H[1]);
    if (N%2 == 0, projector = projector*(id+dyadic*H[2]));
    my(basis = matimage(projector), k = matsize(basis)[2]);
    if (!k, next);
    my(T = apply(h -> matinverseimage(basis,h*basis), H), J = matid(k));
    my(D2 = if(N%2, abs(matdet(T[2]-3*dyadic*J)), 0));
    foreach ([-4,0,4], t3,
      my(D3 = abs(matdet(T[3]-t3*J)));
      foreach ([-6,-2,2,6], t5,
        my(D5 = abs(matdet(T[4]-t5*J)), g = gcd(D2,gcd(D3,D5)));
        my(primes = if(g, select(p -> p>=5, Vec(factor(g)[,1])), [0]));
        foreach (primes,p, listput(rows,[N,q,sign,dyadic,t3,t5,p]));
      );
    );
  ));
  Vec(rows);
}

check_pairs() = {
  my(rows = [], pairs = List());
  foreach ([23,31,127],q,
    rows = concat(rows,concat(possible_rows(q,q), possible_rows(2*q,q))));
  my(single = select(a -> a[1]%2 || a[1]==46, rows));
  my(expected = [[23,23,1,-1,0,-6,5],[23,23,1,1,-4,6,11],[23,23,1,1,4,6,11],
                 [46,23,1,-1,0,-6,5],[31,31,1,1,4,6,5],[127,127,1,1,4,6,7]]);
  check_equal("single-space candidates", vecsort(single), vecsort(expected));
  foreach (rows,a, foreach (rows,b,
    if (a[2]>=b[2] || a[4..6]!=b[4..6], next);
    if (a[7] && a[7]==b[7], next);
    listput(pairs,[a[1],b[1],a[7],b[7],a[3],b[3],a[4],a[5],a[6]])));
  my(wanted = [[23,31,11,5,1,1,1,4,6], [23,127,11,7,1,1,1,4,6],
               [31,127,5,7,1,1,1,4,6]]);
  check_equal("all simultaneous candidates", vecsort(Vec(pairs)), vecsort(wanted));
  print("simultaneous candidates ", wanted);
}

\\ Reduce every eigenform orbit meeting a_2 = 3 through the Sturm bound.
\\ A polynomial gcd handles all residue-field embeddings of its field generator.
check_eisenstein(q,p) = {
  my(space = mfinit([q,2],0), bound = (q+1)\6, orbits = 0, total = 0);
  my(modp = Mod(1,p));
  check_equal("Eisenstein constant", (q-1)%p, 0);
  foreach (mfeigenbasis(space), f,
    my(field = mfparams(f)[4], coeffs = apply(lift,mfcoefs(f,bound)));
    check_equal("integral field generator",
      [pollead(field),vecprod(apply(denominator,Vec(field)))], [1,1]);
    total += poldegree(field);
    foreach (coeffs,c, foreach (Vec(c),a,
      if (denominator(a)%p==0, error("nonintegral power-basis coefficient at ",p))));
    my(common = gcd(modp*field, modp*(coeffs[3]-3)));
    if (poldegree(common)==0, next);
    orbits++;
    for (n=1,bound,
      check_equal([q,p,n], (modp*(coeffs[n+1]-sigma(n)))%common, 0));
  );
  check_equal([q,"degree and orbit count"], [total,orbits], [mfdim(space),1]);
  print("Eisenstein congruence ", [q,p,bound]);
}

run() = {
  determinant_row(31,31,-1,[0]);
  determinant_row(31,31, 1,[2,55,4,4,20]);
  determinant_row(62,31,-1,[1,0,4,0,4]);
  determinant_row(62,31, 1,[2,0,22,2,6]);
  determinant_row(127,127,-1,[3,153,19,3,109]);
  determinant_row(127,127, 1,[7,217161,10352,16,1680]);
  determinant_row(254,127,-1,[5,0,1152,0,384]);
  determinant_row(254,127, 1,[6,0,304,32,4176]);
  check_operators();
  check_pairs();
  check_eisenstein(23,11);
  check_eisenstein(31,5);
  check_eisenstein(127,7);
  print("PASS: six entire newspaces, eight determinant rows, three Eisenstein alternatives");
}

iferr(run(), err, print(err); quit(1));
quit(0);
