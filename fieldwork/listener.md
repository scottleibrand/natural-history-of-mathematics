# After the milk tooth

[Chapter 2](../02-the-milk-tooth.md) · [Series](../README.md)

## A problem the authors actually had

In [the December 19 BSD manuscript](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf), Example 2.11, Definition 2.12, Lemma 2.13 and §2.4, the authors need to recover a dependable average product of two changing scores. They know how each behaves separately. At certain primes the way they vary together is underdetermined. Treating them as independent can give a spectacularly wrong answer.

In Chapter 1 three pair tables refused to fit into one census. Here even one pair table may be hard to pin down. The proof takes advantage of the freedom to decide **where to start measuring**.

A step at p adds log p to the paper’s coordinate. It multiplies a listener’s address by p. When the trace at p is zero, the score velocities run A, D, −A, −D and repeat. Even if A and D are identical, consecutive products alternate between A² and −A². The manuscript averages over two origins a step apart, keeping the underlying law fixed. It handles many primes at once by independently choosing whether to take one step for each. With just 7 and 11 the equally weighted choices multiply the address by 1, 7, 11 and 77. The mother visits all four.

The choice of primes is possible even for a single elliptic curve. For y² = x³ − x, counting solutions modulo 7 and 11 and adding the point at infinity gives 8 and 12. At either prime p the trace, p + 1 minus the count, is zero. This supplies a concrete instance of the recurrence. The story’s particular turf signals are fictional.

## A different cure for mismatched teeth

Write S for the short tooth and L for the long one. Both give opposite reports on opposite inputs. Put a, b, −a under successive stops. With fixed teeth the two charges sum to

    S(a)L(b) − S(b)L(a).

Interchanging the teeth gives exactly the negative of this amount. Taking both readings therefore works even when the teeth have different limits. A listener averages its two readings so its bladder is calibrated in the same units as a single reading.

The paper achieves symmetry by a different route. It averages over independent cuts at both ends so that the same averaged odd response acts on both velocities. For two equally likely tooth sizes that would average SS, SL, LS and LL. Gimlet uses only SL and LS. Those procedures can give different individual readings. With a = b = 3 and stops at 1 and 3, the first average is 4 and the second is 3. Both cancel over neighboring origins. This is a small adaptation for the story, with no claim of a new theorem.

## Why bother with all four corners?

In the order 1, 7, 11, 77 the instrument hears

    dinner + x + z
    dinner − x + w
    dinner + y − z
    dinner − y − w

The seven disturbances are x and y. The eleven disturbances are z and w. They can vary independently across the two parallel edges for each kind. To cancel x with a weighted sum, the first two readings must have equal weights. Canceling y ties the last two. Canceling z and w makes all four equal. Thus no three corners give a nonzero linear estimate immune to every such disturbance. Even beyond linear estimates, changes in dinner can be disguised on any three corners because any four disturbances summing to zero can be written in this form.

The bladder, the constancy of the food signal, the additive interference, and the anatomy are inventions. The proof does not model animals. The four-stop circuit requires the patch to hold steady while the listener turns. At a two-step lag the second velocity is already the negative of the first. Moving the origin no longer guarantees cancellation.

Run `python3 fieldwork/listener.py` at the repository root for finite checks of the example, both tooth rules and the readings. The identities above explain why the cancellations hold beyond the tested values.
