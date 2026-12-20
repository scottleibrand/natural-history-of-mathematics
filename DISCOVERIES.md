# After the exchange

[Chapter 1](01-the-exchange.md) · [Series](README.md)

**Spoilers.** The cobblers are invented. Two consecutive examples in a December 2026 proof manuscript supplied the geography of their nursery and the difficulty of taking a census there.

## The missing surface

Start with two lines drawn on a sheet. Try to paint the first red and the second blue. At a crossing you have a problem. Someone who has never seen the sheet could detect the crossing by discovering which orders for paint cannot be filled together.

In [On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), Example 1.4, the authors count the freedom lost when prescribing two restrictions of a single mathematical object. The companion [elliptic RH paper](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf), §1 and Part II, asks a much stranger question. Can you do geometry by constructing just the records that would be left by a projection from a surface, without first having the surface?

In this construction two lists of readings can be freely prescribed at one level of description. After a change in arithmetic resolution, a part of each reading is forced to agree with a part of the other. Mathematicians call the part both can report a *common quotient*. Counting its size puts a lower bound on the saving in a joint calculation. The story makes that saving edible. No prior map of the missing surface is needed to find the feeding ground.

## A quantity we took straight from the paper

See BSD §3.8.3, Lemma 3.87, equation (3.15), and Example 3.88 on printed pp. 115–116. Fix the place over 11, the two unit thicknesses and the interval of duration 5 from the example. Count one coefficient component. The first band runs from 1 to 3/2. The second is 121 times the first. Only the shift by two powers of 11 contributes. For any portion from a to b of the first band with its counterpart present, the length is

    (log 11)/121 × (1/a − 1/b).

The original density is (log 11)/(121s) times the small change in log s. That change contributes another factor of 1/s when integrating over s. This gives the reciprocal ruler. The whole crossing measures (log 11)/363. Endpoints have zero weight.

To check the fold at 5/4, the reciprocal falls from 1 to 4/5, then to 2/3. The drops are 1/5 and 2/15. Their ratio is 3 to 2. Equal thirds require reciprocal steps of 1/9, hence the two creases in the story. A general cut after a fraction f of the meal is at 1/(1−f/3).

The units matter. In §3.8.4 the proof rescales the density by the square roots of the two frequencies, giving (log 11)/11 per unit of logarithmic length. A species feeding on that quantity would use a different map. The cobblers take the earlier length. There is no claim that it measures physical energy.

## How the housing survey failed

In the next step of the manuscript, Definition 3.89, two nested lists of subspaces called flags are compared on the common quotient. At two chosen thresholds, the fraction of the space in both cuts plays the role of the probability of exceeding both thresholds. One can calculate a valid probability table for each pair.

Use the paper’s example with three lines through the origin in a plane (Examples 2.2 and 3.90). Each line gets one dimension out of two. Any distinct pair shares zero dimensions and spans two. For either member the score is high half the time in the pair table. Exactly one member scores high. A single list of rooms assigning all three scores at once would require three switches each opposite to the other two.

Even an approximate housing survey has a problem. Each room with n claims contributes at least n−1 pairs of claims. Across 100 rooms the 150 claims therefore force at least 50 pair overlaps. Some pair must share at least one sixth of the house. This bound is sharp in proportions. Give equal weight to the six patterns with one or two switches on. Each switch is on half the time and each pair is on together one sixth of the time.

There is no contradiction in probability theory. Sampling a room and measuring the dimension of a subspace are different operations. Three ordinary lines exist together perfectly well. It is the attempt to turn the three comparisons into a common population of rooms that fails.

## What we added

We equipped a model crossing with a copy of that plane throughout and made three feeding specializations possible. The paper does not assert that the particular crossing in Example 3.88 comes with those three lines. Using them together here is a modeling choice. A cobbler can adjust its pull in both directions about a resting tension. At each address the number of independent pulls bounds the rate of feeding. The rates, fixation, tide, and float requirement are fictional laws.

With three different feet, each pair can work a third of the lip. Everyone receives two thirds. With two parallel feet those two must share at most one lip between them, even if the mother can cut arbitrarily many pieces. Demand is four thirds. This obstruction survives any clever rearrangement.

[The exact check](fieldwork/check.py) uses rational arithmetic for the normalized lengths. Run `python3 fieldwork/check.py` from the repository root. It checks all 27 ordered broods, every schedule of pairs on three equal portions, and all nine possible exchanges in the story. Four trades work. Mathematics leaves a mother a choice of which duplicate to trade.

These are checks of the fictional model and selected examples. They do not verify either manuscript. See [the authors’ formalization notes](https://github.com/openai/math/blob/main/lean/docs/386.md) for scope.
