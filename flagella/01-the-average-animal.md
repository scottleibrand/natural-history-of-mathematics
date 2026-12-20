# The average animal

*The Natural History of Mathematics · Flagella · Chapter 1*

The average animal in our pond was incapable of feeding itself in the presence of a shrimp.

We had a good deal of information about the average animal. We knew, for instance, that if it worked either of its two feeding flagella it made a disturbance of one unit in the surrounding water. If it worked both, the disturbance went up to two.

The shrimp could detect half a unit.

On the morning we began to suspect something was wrong with our figures, I watched a particularly fine specimen settle on the inside of a shrimp’s transparent ear, put out both flagella and eat its way through a considerable accumulation of dirt.

The shrimp appeared to enjoy it. At any rate, when the animal came loose, the shrimp made a small adjustment with a hind leg and brought the other ear up underneath it.

“Can you get me the record of that meal?” I asked Bell.

“Which part?”

“The noise it made.”

“Zero.”

“Both flagella going?”

“Yes.”

“Try it again with one.”

In the experimental copy the shrimp ate it.

## A pond with a rewind button

Our pond was one of the more accessible consequences of a change the machines had made in their own education in the spring of 2027. They’d begun growing examples of the mathematics they wanted their successors to understand. Some of the examples had got away from the subject under discussion and acquired a natural history.

The machines supplied a microscope, a set of controls for making small alterations to a copy of the world, and Bell. I’d asked for somebody who could explain the mathematics to a biologist. Bell had asked for somebody who could explain the animals.

We’d been together about a fortnight before we discovered the misunderstanding.

What we called a shrimp was about as long as an eyelash, jointed, nearly transparent, and furnished at the front end with two spreading fans of fine hairs. When a small swimmer passed, the hairs bent in the current it made. The shrimp turned toward the disturbance, folded a fan over the swimmer and combed the contents into its mouth.

I called the fans ears because you could stand behind the animal and make it turn around by tapping very gently on the water.

The ear cleaner was a single pear-shaped cell with a collar of seventeen flagella. Picture a fat radish with its leaves trimmed to seventeen waving threads. Fourteen of them drove it through the water. One, much longer than the rest, fastened by its tip to almost anything it touched. The remaining two lay along the edges of a groove leading into a little pocket in the cell.

It was great fun to watch a small green particle go down the groove. About halfway down it would stop, go back a little way, then shoot the rest of the distance as if somebody inside had just recognized it.

Our first specimen had a brown spot on one side and a habit of winding its long flagellum twice round the hair it was sitting on before getting down to work. We called it Hitch.

During each test stroke, while Hitch was anchored, we could account for its position very economically. East, north and altitude all stayed put. Its nose stayed pointed in the same direction. It could nevertheless do a great deal to the water.

The distinction matters. The first survey of the pond had classified the two short flagella as having no measurable effect. It had been a survey of locomotion.

## What the shrimp heard

Bell could put a little ring of imitation shrimp hairs around Hitch in a copy of the pond. Each hair gave us a small signed number. A bend one way counted as positive, a bend the other way as negative.

The instrument squared each number and added up the squares. We called the result the **noise** of a stroke. A hair that bent three units contributed nine to the noise whichever way it bent. We calibrated the display so that either short flagellum, making one standard stroke by itself, registered one.

The display ordinarily gave us just the total. The underlying list of signed bends, one entry for each hair in a fixed order, is a **vector**. Drawing all several thousand entries as little arrows took long enough that Hitch could have finished lunch by the time we’d found its head.

I was quite content with the total until I saw the zero.

“Suppose the left flagellum pushes a hair one way,” I said, “and the right pushes it back just as far. What do you charge me?”

“Did you do them together?”

“Yes.”

“Nothing. The hair never bent.”

“And if I did them one after the other?”

“Two separate entries on the bill.”

I drew two arrows of equal length, head to tail, pointing in opposite directions. There was our explanation. Hitch was stirring the water in the groove and arranging for the disturbances to cancel out by the time they reached the shrimp.

I wrote *mutual cancellation* in the notebook and was halfway through a rather good drawing of the groove when Bell asked me what an animal would have to do to make a noise of four.

“Work four flagella?”

“It used the same two.”

He showed me a second meal. This animal had fastened itself to the underside of a flake of green scum well out of reach of the shrimp. It gave the water a vigorous pull with both short flagella. The ring registered four.

We tried the left one alone. One.

The right alone. One.

I put the pencil down on top of the drawing.

There’s a nice little question here. If you know how two strokes of one apiece can give you zero, can you account for four with the very same apparatus?

## The extra two

Try it with a single hair. Let each flagellum bend it one unit to the right. Together they bend it two. Two squared is four.

Now put a second hair beside it. Let the left flagellum bend the first hair one unit and leave the second alone. Let the right flagellum leave the first alone and bend the second one unit.

Together the hairs contribute one squared and one squared. Two.

We had three quite different ways of making a pair of strokes, each of which was worth one on its own.

> Same effect on the hairs. Together, four.  
> Separate hairs. Together, two.  
> Opposite effects. Together, zero.

I wanted a word for the part of the bill that came from the two flagella having business with one another.

On a single hair, in the raw units of the instrument, let the left stroke produce a bend of three and the right a bend of two. The individual bills come to nine and four. Together the bend is five, which costs twenty-five.

Twelve extra. Where did the twelve come from?

I drew a square five little squares on a side. I cut it three across and three down. In opposite corners were the original three-by-three and two-by-two squares. In the other corners were two identical rectangles, each three by two.

There were the extra twelve. Twice the product of the two bends.

If the second bend went the other way, the total bend would be one. The bill would drop from thirteen to one. The same twelve, this time a refund.

The rule worked on every hair separately. Add up the bills and it still worked.

Bell gave me the conventional names. The whole extra charge or refund is the **cross term**. Half of it is the **inner product** of the two patterns of movement.

I wrote the rule on a card and propped it against the microscope.

> **To measure an inner product**  
> Take the bill for both together.  
> Subtract the two separate bills.  
> Divide what’s left by two.

For our standard strokes that amounted to taking two off the dial reading and halving the answer.

Four meant an inner product of plus one. Zero meant minus one. Two meant zero.

“One thing about your middle drawing,” Bell said. “You can have a zero inner product even if both flagella bend every hair.”

I thought about that. On two hairs let the first flagellum push both forward. Let the second push one forward and one back. An extra charge on one hair, an equal refund on the other.

We’d found a much more useful sense of *at right angles* than the arrangement of the flagella on the animal’s face. Two patterns with zero inner product are called **orthogonal**. You can turn one up or down without changing what it costs to add a fixed amount of the other.

There was quite a bit of satisfaction in being able to establish a fact about several thousand arrows without looking at a single one.

Unfortunately we’d already done it.

## The animal in the report

We went back to our original survey. Two hundred feeding trials. The left flagellum alone averaged one. The right alone averaged one. Both together averaged two.

Inner product zero.

Bell had kept all the comparisons in a little square table called a **Gram matrix**. The row for the left stroke gave its inner product with itself and then with the right. The row for the right did the same two comparisons in the same order.

> Left　 1　 0  
> Right　0　 1

The ones were our separate bills. The zeros were the result we’d just calculated.

Our report had gone a little farther. It said the animal possessed two independent means of disturbing the water at the ring.

That’s a question of **rank**. How many independently adjustable patterns can you make out there by varying the strengths of the two strokes?

If the two flagella make exactly the same pattern, you can make it stronger or weaker. One adjustment. Rank one.

If they make exactly opposite patterns, you can also make it stronger or weaker. You can even make it go away. Still rank one.

If the two nonzero patterns are orthogonal, you can vary each independently. Rank two.

I’d given our average animal rank two. Neither of the animals we’d examined that morning had managed more than one.

“Suppose we take a hundred animals like Hitch,” I said, “and a hundred like the fellow under the scum.”

Bell put the figures up.

> A hundred zeros.  
> A hundred fours.  
> Average, two.

There’s the whole difficulty in three lines. You can take a pond in which **every single animal has only one independent adjustment** and get exactly the figures we’d used to establish that each had two.

I suggested we try a more searching experiment. Make the left stroke twice as strong as the right.

On Hitch, two forward and one back would leave one. Cost, one.

On the other animal, two forward and one forward would give three. Cost, nine.

Average, five.

On a genuinely orthogonal pair the two strokes would cost four and one. Five.

I tried three against two. One and twenty-five. Average thirteen. Nine plus four. Thirteen.

I was choosing my next pair of numbers when I caught sight of the card on the microscope.

The extra rectangles.

However big I made them, one animal would charge me for both rectangles and the other would give me a refund of precisely the same amount. I could spend the remainder of my appointment varying the strengths of the two flagella and get the wrong answer to my question with ever increasing confidence.

Bell scratched out the title of our report, *The Feeding Apparatus of the Common Ear Cleaner*.

“What would you suggest?” I asked.

“*An Apparatus Consistent with the Accounts.*”

## The photograph we couldn’t take

There was an irritating practical obstacle to putting this right. We’d bought the cheap survey.

We could replay the few individuals we’d kept. For the two hundred feeding trials we had the initial program and enough information to repeat the batch, but keeping a separate copy of every pond at the instant of feeding would have used up the district’s allowance for the week.

We could, however, put an instrument of our choice beside each pond and have the survey return the average reading. This was how we’d got into trouble.

I wanted to know whether there was even *one* feeding trial in the batch in which a cell could make two independent patterns. I’d settle for a yes or no before I went looking for it.

It happens that the three lines above contain nearly everything you need to design the instrument. You’re allowed to change the way the dial works before the readings go into the average. What would you have it report?

I tried counting the meals at which the noise was exactly two.

Bell sketched a possible animal on which the inner product was a half. Its second stroke did some of the work of its first, with a little sideways movement left over that the first couldn’t do at all. Two independent patterns. Noise, three.

My counter would have missed it.

I tried measuring how far the inner product was from zero, ignoring the sign. Bell agreed that would work for our question. Then he asked if I could do it with the parts we already had.

We had a perfectly good squaring device. There was one at the base of every imitation hair.

## Square it while you’ve still got it

For each meal we’d calculate the inner product and square it. Then we’d ask for the average of those squares.

On Hitch, minus one squared gives one. On the animal under the scum, plus one squared gives one. Mix those two kinds in any proportions you like and you’ll get one.

On an animal with two orthogonal strokes you’ll get zero.

On Bell’s animal with an inner product of a half you’ll get a quarter.

The **second moment** is the name for that average of squares. Our first average had let opposites cancel. The second moment would tell us how much there’d been to cancel.

I thought we were ready. Bell had one objection.

“What happens if a flagellum makes a stronger stroke at breakfast than it does at supper?”

We’d calibrated each of our two flagella to give one when tested alone. The batch figures said *on average*. We seemed to have caught ourselves at it again.

We changed the program. At each meal, start three copies in precisely the same condition. In one copy test the left stroke. In one test the right. Adjust their strengths locally until each costs one. In the third copy run those two calibrated strokes together. All this before letting the animal advance to the next beat. We’d checked in the range we used that the bends added and that doubling a stroke quadrupled its separate bill.

That evening we got our answer.

**Nine tenths.**

I told Bell to order storage for twenty animals.

He asked me which twenty.

I hadn’t got that far.

## Why twenty?

There’s a useful way of looking at the square we’d just measured. It gave me my first idea of what to look for inside a real ear cleaner.

Call the first pattern East. There’s nothing geographical about the name. It’s the entire arrangement of bends on the ring when the left flagellum works.

Take the second pattern. How much of it can you imitate with East alone?

Suppose the inner product is three fifths. Take three fifths of East out of the second pattern. The remainder has zero inner product with East. You can check the subtraction on the card. A whole unit of East has inner product one with itself, so taking away three fifths of it uses up exactly the three fifths we measured.

Now picture a right triangle. The second pattern is the sloping side of length one. The part along East is three fifths. That leaves four fifths going off at right angles.

The bit of the bill you can’t reproduce with East is four fifths squared, or sixteen twenty-fifths.

There’s a quicker way to get it. One whole bill minus the square of the inner product. One minus nine twenty-fifths.

I wrote a second card.

> **The residual** is what’s left of the second pattern after the best imitation the first can manage.  
> For two unit patterns, the residual’s share of the bill is **one minus the squared inner product**.

The piece we’ve taken out is the **projection** onto East. There’s a reason to call it the best imitation. If you take out any more or any less, you leave the same sideways bill and add a charge for the mistake along East. There’s no refund to be had between them. They’re orthogonal.

A residual of zero means rank one. Any positive amount means rank two. Even the tiniest sideways ability gives you a new direction, though it might be a very expensive way of getting anywhere.

In our two hundred trials the average squared inner product was nine tenths. That left a tenth of a bill per trial that couldn’t be imitated. Twenty whole bills altogether.

No trial could contribute more than one.

So there had to be **at least twenty** occasions on which an ear cleaner had two independent ways of disturbing the ring.

Perhaps all two hundred had a little sideways ability. Perhaps twenty had a great deal. I knew how much ability we had in the aggregate and how few meals could possibly account for it.

I still hadn’t seen one.

## The first mouthful

We had one other economy available to us. We could tell the instrument to keep the first pond in which something interesting happened.

Bell set it to keep the first positive residual. I asked him to keep the beat before and the beat after as well.

Our specimen was Hitch.

I recognized the brown spot. Bell had recognized the double turn of the anchoring thread. The program had picked out the beginning of the very meal with which we’d started. Our batch had sampled one beat at a time, sometimes several beats of the same meal. We’d been rather free with the word *meal*.

I’d asked for the noise it made while it ate. The instrument had kept the instant at which it opened its mouth.

A little green sphere, appreciably wider than the groove, was lodged across the entrance. The two short flagella were working against opposite sides of it. One had slipped off. The sphere rolled a quarter turn and the lip opened to let it in.

For that one beat the left flagellum was sweeping along the groove and the right one was sticking straight out into the water.

Each alone gave one. Together, two.

On the preceding beat the two together had given zero. On the following beat, zero again.

I asked for a longer piece of film.

Just before opening its mouth Hitch went to the trouble of unwrapping one turn of its anchoring thread. It let itself swing in behind the thick shaft of the hair. There it took the first mouthful. Then it hauled itself out again, put the second turn back and resumed its work on the exposed side.

I’d taken the winding and unwinding for a little personal eccentricity.

“Can you put a ring in there?” I asked.

“The ring’s already there. It says two.”

“I mean can you show me what the shrimp feels?”

The shaft stood between the outstretched flagellum and the sensitive branches of the fan. On our ring close to Hitch the bill was two. Out at the living branches it came to less than a quarter.

We tried a copy in which Bell kept the second turn snug. Hitch got the green sphere into its mouth out in the open.

The shrimp got Hitch.

We had the instrument tally the readings for the whole batch and retain just the identifying marks and mouth positions on the exceptional beats. Ninety zeros, ninety fours and twenty twos. All twenty twos came at the opening of a tight mouthful. They belonged to seven individuals.

I canceled the order for twenty animals.

That distinction between a count of moments and a count of animals had very nearly cost the survey another week.

## The seventeenth flagellum

I wanted one prediction we could take to a pond we hadn’t been through.

If the winding of the thread was a way of getting under cover for a noisy mouthful, what would Hitch do with a particle small enough to go down the groove without spreading it?

We found a young ear cleaner on the tip of a shrimp’s fan. It had wound itself on with three turns. A procession of little green beads was coming along the hair toward it, the products of the breakup of a colony farther up the fan.

Bell marked the ones wider than the groove. He put the marks where I couldn’t see them.

For the next few minutes I called out “large” every time a turn came off the hair and “small” whenever the animal let a bead go straight in.

I got eleven right in succession. On the twelfth I called small.

The bead was enormous.

The animal had all three turns fast. It worked the bead down the outside of the groove a little way, held it against the shaft with the side of its body, and waited.

The shrimp began to comb the fan.

As the comb went past, the bead split neatly in two.

The ear cleaner ate the halves.

I’ve kept that piece of film. You can watch it half a dozen times before you notice that the animal has gone to some trouble to put the bead in the path of the comb.

In our first inventory we’d allowed it fourteen flagella for swimming, two for feeding and one for hanging on.

I put a question mark beside the number of things it could do with a shrimp.

---

[Field notes · How the authors of the BSD manuscript faced the same averaging trap](notes.md) · [Series](../README.md) · [Next · The missing tooth](02-the-missing-tooth.md)
