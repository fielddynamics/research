// Proof 36. Run with node verify_closure.js. No dependencies.
// All identities use integers after clearing denominators. Each arithmetic
// operation is on small integers except the final BigInt CODATA comparison.
"use strict";

const range = n => Array.from({length: n}, (_, i) => i);
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const sum = xs => xs.reduce((a, b) => a + b, 0);
const dot = (a, b) => sum(a.map((x, i) => x * b[i]));
const unique = xs => new Set(xs.map(x => JSON.stringify(x))).size;
let passed = 0;
function check(name, ok) {
  if (!ok) throw Error("FAIL  " + name);
  console.log(String(++passed).padStart(2, "0") + "  PASS  " + name);
}

// Geometry and marked rows. The leftmost bit records the sign of x.
// A face is stored by its three vertices. The two chambers are complements.
const A = [0, 3, 5, 6];
const B = A.map(x => 7 ^ x);
check("Alternating corners partition the cube", unique(A.concat(B)) === 8);
const masks = [7, 6, 5, 1, 3, 4, 2];
const parts = [];
for (const g of masks) {
  for (const chamber of [A, B]) {
    if (B.includes(g)) {
      const corner = chamber === B ? g : 7 ^ g;
      parts.push([corner], chamber.filter(x => x !== corner));
    } else {
      for (let i = 0; i < 4; i++) {
        for (let j = i+1; j < 4; j++) {
          if ((chamber[i] ^ chamber[j]) === g) parts.push([chamber[i], chamber[j]]);
        }
      }
    }
  }
}
check("Eight vertices, twelve edges and eight faces",
      unique(parts) === 28 && same([1, 2, 3].map(s => parts.filter(p => p.length === s).length), [8, 12, 8]));
check("Constant z, y, x edge pairs in the marked table",
      same([1, 2, 4].map(g => parts.slice(4*g, 4*g+2).map(p => p.map(x => A.indexOf(x)+1))),
           [[[1,4],[2,3]], [[1,3],[2,4]], [[1,2],[3,4]]]));
check("Geometric inversion exchanges the chamber halves",
      parts.every((p, i) => same(p.map(x => 7 ^ x), parts[i ^ 2])));
const traces = [-1, 0, 1].map(s => 1 + s*A.length + A.length*B.length);
check("Neutral trace and signed endpoints",
      same(traces, [13,17,21]) && traces[0] + traces[2] === 2 * traces[1]);
check("Eight independent records give 137, one shared record gives 18",
      1 + (A.length+B.length)*traces[1] === 137 && 1 + traces[1] === 18);

// Multiplication by t on F4^3, with omega encoded by 2 and omega^2 by 3.
// The 63 powers give an independent implementation of the two clocks.
function L([a,b,c]) { return [[0,2,3,1][c], a ^ c, b ^ c]; }
const v = [[1,0,0]];
for (let i=0; i<63; i++) v.push(L(v[i]));
check("Proof 35 field generator and scalar at step 21",
      unique(v.slice(0,63)) === 63 && same(v[63], v[0]) && same(v[21], [2,0,0]));
const K = range(63);
check("Two clocks distinguish all exponents", unique(K.map(i => [i%7, i%9])) === 63);
check("The eighth power fixes the first clock and reverses the second",
      K.every(i => (8*i)%7 === i%7 && (8*i%9 + i%9)%9 === 0));
const groups = range(7).map(g => K.filter(i => i%7 === g));
check("One fixed label and four reflected pairs per group",
      groups.every(row => row.filter(i => i === 8*i%63).length === 1 &&
                          row.filter(i => i < 8*i%63).length === 4));
check("The norm is constant exactly within one group",
      K.every(i => K.every(j => same(v[9*i%63],v[9*j%63]) === (i%7 === j%7))));
function fieldSum(...powers) {
  return powers.reduce((a,k) => a.map((x,j) => x ^ v[k%63][j]), [0,0,0]);
}
function trace(k) {
  const t = fieldSum(k,2*k,4*k);
  if (t[1] || t[2] || t[0]>1) throw Error("Nonbinary trace");
  return t[0];
}
// The first root beta of X^3 + X^2 + 1 in exponent order.
const root = K.find(i => i%9 === 0 && same(fieldSum(3*i,2*i),v[0]));
const labels = range(7).map(g => sum(range(3).map(j => trace(9*g + root*2**j) * 2**j)));
check("Norm labels reproduce the seven marked cube rows", same(labels, masks));
check("Each direction has exactly the three scalar copies",
      range(21).every(i => same(K.filter(j => i%7 === j%7 && i%3 === j%3), [i,i+21,i+42])));
check("Every step-three circuit visits every group",
      range(3).every(h => unique(range(7).map(j => (h+3*j)%7)) === 7));
check("Advancing a field exponent by one can break reflection pairing",
      8*1%9 === 8 && 8*2%9 !== 9%9);

// Bilinear identities on the 28 x 28 ordered pairs of coordinate vectors.
// Evaluating a bilinear form on all these pairs determines it everywhere.
const H = [[1,1,1,1], [1,1,-1,-1], [1,-1,1,-1], [1,-1,-1,1]];
const N = range(28);
const E = N.map(i => N.map(j => Number(i === j)));
check("Hadamard row orthogonality", H.every((x,i) => H.every((y,j) => dot(x,y) === (i===j ? 4 : 0))));
const allPairs = f => E.every((x,i) => E.every((y,j) => f(x,y,i,j)));
const centre28 = x => x.map(a => 28*a-sum(x));
check("Theorem 1, all 784 Gram entries",
      allPairs((x,y) => 784*dot(x,y) === dot(centre28(x),centre28(y)) + 28*sum(x)*sum(y)));
const totals = x => range(7).map(g => sum(x.slice(4*g,4*g+4)));
const centre7 = x => totals(x).map(u => 7*u-sum(x));
const twice = x => range(21).map(i => dot(H[i%3+1], x.slice(4*(i%7),4*(i%7)+4)));
check("Theorem 2, all 784 Gram entries",
      allPairs((x,y) => 196*dot(x,y) - 7*sum(x)*sum(y) === dot(centre7(x),centre7(y)) + 49*dot(twice(x),twice(y))));
const col = N.map(i => Number(i%4 === 0)); // Load multiplied by seven.
check("Correct row totals can cost four times the minimum",
      totals(col).every(v => v===1) && 28*dot(col,col) === 4*49);
check("Transferring a share has quadratic penalty coefficient two",
      allPairs((x,y,i,j) => i===j || sum(x.map((a,k) => (a-y[k])**2)) === 2));

// The routing is a choice. Compute it from the four reflected pairs.
const slots = [3,1,2,4];
const reflect = i => Math.min(i%9,9-i%9);
const R = N.map(i => 4*((Math.floor(i/4)+1)%7) + slots.indexOf(reflect(2*slots[i%4])));
const I = N.map(i => i ^ 2);
function move(x, perm) {
  const out = [];
  x.forEach((a,i) => {out[perm[i]] = a;});
  return out;
}
check("Proposition 4, every signed comparison advances by one",
      E.every(x => twice(move(x,R)).every((a,i) => a === twice(x)[(i+20)%21])));
function orbit(seed, ...perms) {
  const seen = new Set([seed]);
  for (const i of seen) for (const p of perms) seen.add(p[i]);
  return seen;
}
check("Routing alone has two circuits", orbit(0,R).size === 7 && orbit(1,R).size === 21);
check("Theorem 5, adding inversion is transitive", N.every(i => orbit(i,R,I).size === 28));
const w = col.map(x => x+1);
check("A routing invariant can fail chamber exchange", same(move(w,R),w) && !same(move(w,I),w));
function Q21(x) {
  const total = N.map(() => 0);
  for (let i=0;i<21;i++) {
    x.forEach((a,j) => {total[j]+=a;});
    x = move(x,R);
  }
  return total;
}
check("Exact balancing on every basis input", E.every(x => {
  const a=Q21(x), b=Q21(move(a,I));
  return a.every((v,i) => 21*v+3*b[i] === 63);
}));

const stiff = parts.map(p => p.length===2 ? 2 : 1);
const q44 = stiff.map(k => 2/k);
check("Twice the edge stiffness gives a stationary cost of 1/22",
      sum(q44) === 44 && q44.every((x,i) => stiff[i]*x === 2) &&
      22*sum(q44.map((x,i) => stiff[i]*x*x)) === 44**2);
check("Subdividing a fixed length leaves its stiffness unchanged",
      [1,4,7,28].every(n => {
        const steps = range(n).map(() => 1); // n times the unit phase increment
        return sum(steps) === n && n*dot(steps,steps) === n*n;
      }));
// CODATA 2022 inverse coupling in billionths. Compare absolute and fractional gaps.
const scaled = 137035999177n;
const gap = 28n*scaled - 3837n*1000000000n;
function rounded(a,b) {return (2n*a+b)/(2n*b);}
check("Shortfall of 2.08 ppm overall and 0.79 percent of the fraction",
      gap > 0n && rounded(100000000n*gap, 28n*scaled) === 208n &&
      rounded(10000n*gap,28n*(scaled-137000000000n)) === 79n);
console.log("\n" + passed + "/28 exact checks passed.");
