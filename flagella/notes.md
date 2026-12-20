# Hitch’s two strokes

[Chapter 1](01-the-average-animal.md) · [Series](../README.md)

Read after the story. The pond is fictional. The averaging problem is one of the obstacles in the December 19, 2026 [Birch and Swinnerton-Dyer manuscript](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf). Start at §1.3.3, printed pp. 9–10. See also Example 8.1, the discussion on pp. 507–508, and Lemma 10.80.

## What to keep

**Vector.** A fixed-order list of signed responses. One per hair here. A body can be stationary in three spatial dimensions while the pattern of water movement around it changes in thousands of measured components.

**Squared length.** Square the entries and add. This is the ring’s noise reading Q. A displacement of three east, four north and twelve up has squared length 9 + 16 + 144 = 169. Its length is 13. Its projection onto the horizontal plane has length 5. East and north need not be equal. Exactly northeast in an ordinary compass frame means equal positive components.

**Inner product.** Multiply corresponding entries and sum. The extra bill for combining two patterns u and v is twice their inner product. This cross term lets you recover alignment from three scalar readings.

    c = [Q(u + v) − Q(u) − Q(v)] / 2

**Orthogonal.** Inner product zero. Extra charges on some hairs can balance refunds on others.

**Gram matrix.** A table of all pairwise inner products, including each vector with itself. For two patterns normalized to unit length, its rows are (1, c) and (c, 1). Its **rank** counts independent patterns accessible by linear combinations. This counts abilities visible at the ring. Different motions in the groove can look identical there.

**Projection and residual.** The best imitation of v using a unit u is cu. The leftover v − cu is orthogonal to u. Its squared length is 1 − c². A positive residual proves rank two for this pair. Its size tells how much the second control adds. For unequal nonzero patterns, normalize before using this shortcut.

**Second moment.** Average the squares of the individual values. Squaring their average instead discards variation. For unit responses with c = ±1 equally often, the mean Gram matrix has rank two, although every individual matrix has rank one.

## Rebuild the result

A mean c² of 0.9 over 200 trials forces at least 20 rank-two trials. Each contributes at most one to the sum of 1 − c². The count can be larger. If c alternates between plus and minus the square root of 0.9, all 200 trials have rank two with exactly the same first two moments. Hitch’s precise tally and the seven identities require extra observations.

[The check](check.py) uses exact fractions. Run `python3 flagella/check.py` from the repository root. The two entries used in this model are coordinates in a plane of response patterns. They need not correspond to two particular hairs. The program checks the arithmetic and an illustrative finite model. It does not simulate fluid dynamics.

## Where this enters the proof

The authors want to get from a zero of order r of an elliptic curve’s L-function to r independent rational points. They vary coupled conditions and recover inner products from quadratic changes in dimension. The first difficult leap is to certify the presence of enough independent directions from indirect data.

The manuscript exhibits the same trap with random signs. Form a matrix whose entry in row i and column j is the product of two signs. Every row is a copy of the first or its negative. Rank one. With independent fair signs the average is the identity matrix, whose rank is the entire number of rows.

In the argument sketched on p. 10 the auxiliary rank bound is 4r. The authors estimate the expected sum of squared deviations of the leading 4r normalized eigenvalues from 1/4. A missing direction leaves a zero, which alone costs 1/16. The expected cost tends to zero. Thus for large enough samples some realizations have all the required directions. More work recovers rational points. Hitch’s residual budget is a two-control illustration of the logic. The authors use a different second-moment estimate.

## Limits of the pond model

During a test beat the posture is fixed. Ring bends add linearly over the calibrated amplitude range. Noise measures squared response at one observation surface, not total energy or the signal at every distance. Cancellation at the ring need not cancel motion at the mouth. The shrimp’s living hairs are a different instrument. Its protective shaft, detection threshold, the timing of movements and the episodes on film are narrative assumptions. The beat counts give no independent estimate of prevalence across animals.
