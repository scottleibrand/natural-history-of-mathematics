# After the arithmetic of halves

[Chapter 2](../02-the-arithmetic-of-halves.md) · [Series](../README.md)

## Why this particular piece of mathematics?

The [elliptic RH manuscript](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf) needs to control an enormous sum of local coincidences. In its synthetic intersection theory, agreement between two restrictions at a prime saves some of the cost of imposing them together. Every such saving helps on one side of an inequality. For the argument to constrain anything, the savings must face a common limit on the other side. The authors relate these savings to weighted point counts. Their eventual goal is enough cancellation in sums of traces to exclude zeros away from the critical line.

The older arithmetic in the story is a small, exact case of that accounting. Start with pp. 17–18, Example 2.1 and Theorem 2.34, equation (2.17). For the larger argument see §1, Part II on local savings and §10 on the global bound. The latter uses additional symmetry and limiting arguments. Theorem 2.34 alone does not prove the final bound.

## Count the choices

A track on two wheels with n stops contains n settings for any primitive stroke. Primitive means the two components have no common divisor greater than one, so no shorter integral step points in that direction. If two tracks share g settings, the pair reaches n²/g settings. Each destination has g descriptions. Any shared movement can be transferred from one foot to the other without changing the destination, and any two descriptions differ by exactly such a transfer.

Taking logarithms turns this into addition with a deduction for overlap. With n = 8, g = 4, measuring in binary choices gives 3 + 3 − 2 = 4. The two children need five between them. The proportional food rule is fictional. The counting is exact.

## The single number behind the fork

For strokes (a,b) and (c,d) the unsigned area D is |ad − bc|. To see the formula without a projection rule, slide the second tip by c/a copies of the first stroke until it lies on the vertical axis. Its new vertical coordinate is d − bc/a. The horizontal distance of the first tip from that axis is |a|. Multiply. If a is zero, interchange the axes.

Use integer changes of coordinates to straighten the first primitive stroke into (1,0). For example, find integers r,s with ra + sb = 1 by the Euclidean algorithm. Use rows (r,s) and (−b,a). The matrix has determinant one, so this change is reversible on every wheel. The second stroke now ends at (rc + sd, ad − bc). For a multiple k of that stroke to lie on the first track, n must divide kD. Exactly gcd(n,D) values of k modulo n work.

Thus the 3 and 4 tests force 12 to divide D. The 8 test excludes zero. Two strokes shorter than four enclose less than 16 units of area, forcing D = 12. For 5 the overlap is one, the resting position. The pair reaches all 25 settings. **Try nine before running the code.** The tracks meet three times and the pair reaches 27 of 81 settings.

Without a size bound the answer could change. Strokes (1,0) and (1,60) give the same overlap counts at 3, 4 and 8 but coincide completely at 5.

## Where the proof goes beyond the story

At a prime power the logarithm of the overlap is the smaller of the available depth and the exponent of that prime in D times log p. Sum at independent primes, choosing one depth at each. The result cannot exceed log D for D positive. Counting both 4 and 8 as independent evidence would spend the same twos twice.

Theorem 2.34 generalizes this control to intersections that grow upon specialization. In the notation of the paper, the weighted sum of excesses is at most h(U) + h(V) − h(U ∩ V) − h(U + V). For independent primitive lines in the ordinary Euclidean plane the height bound here is log of the product of their lengths. The determinant bound can be sharper. The paper works with real-valued ranks and intervals of depths. A warning on p. 17 motivates the extra machinery. Dividing dimension by a growing size can make a single line disappear from the rank account while its height remains consequential.

The strokes, food law and story are inventions. [Run the finite check](halves.py) with `python3 fieldwork/halves.py`. It verifies 16 ordered signed possibilities, including the example diamond, without assuming which pair the animals have.
