# A plane decomposition on 13 points

The problem uses straight segments between a common set of points in general position. Each layer consists of vertex-disjoint stars and has no crossing. Edges in different layers may cross. Each unordered pair must occur once.

## An exact certificate

Number the vertices 0 through 12. Use the label as the horizontal coordinate and take the vertical coordinates in order:

```text
0 -1436 -1609 -1903 -1692 -2119 -2792 -3065 -3388 -3673 -14374 -4233 0
```

Use a, b, c for 10, 11, 12. Each line specifies one layer. In each word, join the first character to each remaining character.

```text
036a    1279b   845c
702345  6189b   ca
b058c   4123    a679
905bc   3128a   647
c01236  a45b    978
807a    51236   49bc
2069    18a     b37    54c
0145    28ab    369    7c
```

Every line uses all 13 vertices. The first six layers have ten edges each and the last two have nine. The [checker](check.py) compares the multiset of all 78 edges with the complete graph. The smallest absolute oriented double area among the 286 triples is four. For each pair of disjoint edges in the same layer, the checker verifies that one edge has its endpoints strictly on one side of the line through the other. It also rejects controls with a row missing, a row repeated and a changed point configuration.

[Antić, Glišić and Milivojčević, Conjecture 4](https://arxiv.org/pdf/2402.11044#page=11) attributes the bound to Pach, Saghafian and Schnider. At n = 13 and k = 4 the bound is 65/8, which requires at least nine layers. Eight suffice even if every layer must use all points.

Optimality follows from the classical star arboricity bound of Akiyama and Kano, *Path factors of a graph* (1985), as recalled by [Nie, Ren and Wu, p. 1](https://arxiv.org/pdf/2509.18567#page=1). Here is a direct proof for this instance. In seven layers every vertex must center a star at least once to reach its twelve neighbors. Counting one center per nonempty star, at most 7 × 13 − 78 = 13 centers are available in total. Every vertex would therefore be a center exactly once. Two would share their unique layer, leaving no way to include their mutual edge. Thus eight is optimal.

## A proposed general formula

Let fₖ(n) minimize the layer count over all point sets, with at most k nontrivial stars per layer. Unused points are allowed here. Let Fₖ(n) be the abstract minimum with no geometry. We propose the following for **n ≥ 4 and k ≥ 4**.

| Size | fₖ(n) = Fₖ(n) |
|---|---|
| Odd | (n + 3)/2 |
| Even, n ≤ 2k | n/2 + 1 |
| Even, n > 2k | n/2 + 2 |

### Relation to known results

[Pach, Saghafian and Schnider, Conjecture 8 in the 2025 journal version](https://doi.org/10.1016/j.comgeo.2025.102186) concerns covers of an abstract complete graph. Our target above is the geometric formulation in Conjecture 4. [Nie, Ren and Wu, p. 2, Theorems 1.2 and 1.5 and the following paragraph](https://arxiv.org/pdf/2509.18567#page=2) already give the abstract lower bound n/2 + 2 for even n > 2k and attain it for n ≡ 4 (mod 12), k ≥ 4. Their work already refutes the abstract bound. The proposed construction here realizes the minima by straight segments for the full range in the table. A layer may omit points. Only stars containing edges count toward k.

The placement matters. For convex point sets Theorem 1 of Pach, Saghafian and Schnider requires at least n−1 layers even without a star cap. [Kainen, Theorem 2](https://arxiv.org/pdf/2412.00971#page=3) permits one cross-cap page, where antipodal edges can be drawn together. That page is unavailable in the straight-line plane problem.

### Placement

Use successive pairs a₁,b₁,…,aₜ,bₜ. For triples in this order the orientation sign depends only on their letters.

| Letters | aaa | aab | aba | abb | baa | bab | bba | bbb |
|---|---|---|---|---|---|---|---|---|
| Sign | + | − | + | + | − | + | − | − |

Here + is counterclockwise. This is a version of the comet construction in the star-forest paper. Start with (0,0), (1,0), (0,1), (1/4,1/4). Given the last pair A,B, take A′ just beyond A away from B, turning the vector B−A slightly clockwise before subtracting a small positive multiple from A. Then (A,B,A′) is positive. With an earlier point u the sign of (u,A,A′) is opposite to that of (u,A,B), as required. Place B′ very close to B towards the midpoint of A and A′. The signs of (A,B,B′), (B,A′,B′), (A,A′,B′) are respectively +,+,−. For earlier u the sign of (u,B,B′) is that of (u,B,A). All triples with distinct old limits keep their signs by continuity, including the pair B,A′ whose old order reverses. Finitely many strict tests allow the displacements to be chosen sufficiently small at each step.

### Layers

For even n = 2t, use the following stars in layer i for i = 0,…,t+1, omitting missing centers and empty stars.

| Center | Leaves |
|---|---|
| b at index i−1 | earlier b vertices |
| a at index i | earlier a vertices and b at i |
| a at index i+1 | later b vertices |
| b at index i+1 | later a vertices |

These stars use disjoint vertex sets. For j > l, the pairs bⱼbₗ and aⱼaₗ occur in layers j+1 and j respectively. Both mixed pairs with indices j,l occur in layer l−1. The same-index pair at j occurs in layer j.

The line through aᵢ,bᵢ separates earlier a vertices from earlier b vertices and all later vertices. This separates the second star from the others. A line through two b vertices has all later points on one side. This separates the first star from the last two. For j = i+1 and m,h > j, the line bⱼaₕ has aⱼ and bₘ on the same side, by the signs aba, bab and the reverse of bba. Thus the two remaining stars do not cross. Absent stars need no test.

Deleting bₜ removes the last layer entirely, yielding t+1 layers on 2t−1 points. For even n ≤ 2k use instead the paired stars of [Nie, Ren and Wu, p. 2](https://arxiv.org/pdf/2509.18567#page=2). In layer i connect aᵢ to all later a and earlier b vertices and bᵢ to all later b and earlier a vertices. Include the same-index matching as one further layer. To see planarity, the line through aᵢ,bᵢ separates earlier a vertices from later a and earlier b vertices. For an edge from bᵢ to a later b, use the lines of the aᵢ star. Both b endpoints lie on the negative side of each line from aᵢ to a later a (aab or reversed aba), and on the positive side of each line from an earlier b to aᵢ (bab). Same-index segments are pairwise disjoint by that table.

[An additional check](layers.py) constructs integer coordinates realizing the table for up to nine pairs. It verifies the paired construction for even orders 4 through 18 and the four-star construction for odd orders 5 through 17 and even orders 10 through 18. It does not replace the induction.

### Lower bounds

Count unused vertices temporarily as singleton stars and choose one center per star. In m layers the sum of the numbers d(v) of center appearances is nm − n(n−1)/2. A vertex never chosen as a center requires m ≥ n−1. Two vertices with d = 1 cannot center stars in the same layer. These facts give the odd bound by the same argument as for 13 vertices, and rule out m ≤ n/2 for even n.

For completeness we give a counting argument for the known even lower bound. For n = 2t > 2k suppose m = t+1. All d are positive and sum to 3t. The count p of vertices with d = 1 satisfies t ≤ p ≤ t+1. A vertex u with d = 2 cannot share its two center layers with two distinct single-use centers v,w. If vw occurs at v, then w is a leaf of v there and a center together with u in its only other possible layer for uw. Thus uw is impossible. If p = t+1, every layer has a single-use center and at least one vertex has d = 2, a contradiction. Hence p = t and the others all have d = 2. The one layer free of single-use centers must contain all t of these as centers. Each such u must meet the single-use center from its other layer here. Thus these t stars are nontrivial, exceeding k. This completes the argument.
