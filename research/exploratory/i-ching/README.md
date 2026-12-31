# The I Ching and the geometry of field closure

Draw three broken lines, one above another. Join the two halves of the bottom line. In the *I Ching*, Earth has become Thunder.

Change the middle line next, then the top. You have passed through Lake and arrived at Heaven. Keep the four drawings somewhere handy. In a moment we will follow the very same path along the edges of a cube.

![Earth, Thunder, Lake and Heaven. Green marks the line that changes and its matching digit.](diagrams/introduction/01-change.svg)

*Read from left to right. The digits record the lines from the bottom up. Watch the highlighted 1 move one place to the right at each step.*

This introduction follows one question through the research programme of **Gravity Field Dynamics (GFD)**. If a pattern of lines tells us where a disturbance begins, how much can we tell about the way it will move?

[Read the illustrated PDF · 49 pages](GFD-Circulation-in-the-Octahedral-Core.pdf) · [With proofs · 55 pages](GFD-Circulation-in-the-Octahedral-Core-With-Proofs.pdf) · [Study 36 · Latest findings](DDEE/README.md) · [Watch the experiment](core-circulation/time-pulse/TIME-pulse.mp4)

## Part I · An ancient language of change

### 1. The Book of Changes

The *I Ching*, or *Yijing* (易經), is a Chinese classic built around 64 figures. Each has six horizontal lines. A line can be broken, associated with **yin**, or unbroken, associated with **yang**. A figure of six lines is called a **hexagram**.

The book grew over centuries. Its early layers belong to a tradition of divination. A reader would consult the text attached to a figure and sometimes to particular lines within it. Later writers explored what the figures might teach about nature, human conduct and the right time to act.

Consider a familiar image from the book. Fire burns above wood. Above the fire stands a vessel in which raw ingredients become a meal. The hexagram called *Ding*, the Cauldron, brings those images together. Its lower three lines form the sign associated with Wind or Wood. Its upper three form Fire.

We will return to the Cauldron several times. It gives us a way to keep our bearings as we move from a picture to a number, from a number to a place, and finally from a place to a measurement.

### 2. What Leibniz recognised

In 1679, the German mathematician Gottfried Wilhelm Leibniz was already working out how to do arithmetic using only two digits. The value of a digit depends on where it stands. In ordinary decimal writing the places are worth units, tens, hundreds and so on. In binary the places are worth one, two, four, eight and so on.

For instance, the number five needs one four, no twos and one unit. In binary we write **101**.

Leibniz described his arithmetic to Joachim Bouvet, a Jesuit scholar at the court of the Kangxi emperor in Beijing. In 1701 Bouvet sent him a diagram of the hexagrams in an arrangement associated with the eleventh-century scholar Shao Yong. The letter reached Leibniz in 1703. In his [account of binary arithmetic](BOOK_OF_CHANGES_AND_PI.md) he discussed the remarkable correspondence he saw.

Give a broken line the digit 0 and a solid line the digit 1. With six places you can write every integer from 0 to 63. All 64 patterns were there.

The distinction between **pattern** and **arithmetic** matters. The figures are much older than Leibniz. Reading them as place-value numbers is a particular interpretation. The traditional order in which the hexagrams appear in the book is different from the binary order we will use below.

[Leibniz and Bouvet’s correspondence](https://archive.swarthmore.edu/leibniz-bouvet/index.html)

### 3. A family of eight

Three lines make a **trigram**. There are two choices for the bottom line, two for the middle and two for the top. That gives eight possibilities.

The *Shuo Gua* (說卦), a traditional commentary on the Changes, introduces them as a family. Heaven and Earth are the parents. The six children each have one line that differs from the other two.

![Heaven, Thunder, Water and Mountain above Earth, Wind, Fire and Lake. Figures in the same column have opposite lines.](diagrams/introduction/02-family.svg)

*The sons follow Heaven in the top row. The daughters follow Earth below. Read down a column to find two figures with every line reversed.*

Look at Thunder, Water and Mountain. Their single solid line climbs from bottom to top. Read the digits in that order and you get `100`, `010` and `001`. With place values four, two and one, the three sons have numbers 4, 2 and 1.

Now look at the daughters. Follow the gap in the broken line of Wind, Fire and Lake. It climbs in precisely the same way.

Switch every line of Thunder and you obtain Wind. Water becomes Fire. Mountain becomes Lake. We will call two figures related in this way **complements**.

[The family in the *Shuo Gua*, section 10](https://ctext.org/book-of-changes/shuo-gua/zh)

### 4. The Cauldron in a table of 64

Choose a lower trigram and an upper one. Each of the eight lower figures can go with any of the eight upper figures. That gives an eight-by-eight table, with each hexagram appearing once.

![All 64 hexagrams. The highlighted cell is at lower trigram 011 and upper trigram 101.](diagrams/introduction/03-register.svg)

*Start at row 011 and move across to column 101. The highlighted hexagram is the Cauldron.*

Read its bottom three lines first. Wind is `011`, or 3. Fire is `101`, or 5. We can now give the Cauldron a short address, **(3, 5)**. The order matters. Fire below Wind lives in a different square.

The *I Ching* gives us a natural reason to keep the order. In the simulation, changing the order can change the orientation of a reading. To see where that orientation comes from, we need a little geometry.

## Part II · A cube inside the table

### 5. Three choices of direction

Imagine a room. Mark one wall of each opposite pair 0 and the other 1. A corner is where three walls meet. Name the corner by reading off their three digits in a fixed order.

You have just given a home to every trigram.

![The eight corners of a cube. Green arrows run from Earth through Thunder and Lake to Heaven.](diagrams/introduction/04-cube.svg)

*Trace the green path down the front of the cube, along its base and then towards the back. At each step exactly one digit changes.*

Return to the four figures we drew at the start. Joining the bottom line takes you from Earth `000` to Thunder `100`. Joining the middle line takes you to Lake `110`. Joining the top line takes you to Heaven `111`.

That is a shortest route between two opposite corners. There are six such routes. You can change any of three lines first, either of the remaining two next, and the last line is then settled. The diagram shows one of those six choices.

### 6. Two tetrahedra

Choose Earth and the three daughters. Count the solid lines in each. Earth has none and each daughter has two. These are the four **even** corners. Heaven and the sons have three or one. They occupy the four **odd** corners.

Pick any two different even corners. To get from one to the other you must change an even number of digits. With only three digits available, that number has to be two. So each pair lies across a square face of the cube, at the same distance as every other pair.

Four points, all six distances equal. That is a regular tetrahedron. Exactly the same argument works for the odd corners.

![Two drawings of the same cube. TetA joins the four even corners in blue. TetB joins the four odd corners in orange. The two coloured diagonals cross at the centre of the front square when the drawings are combined.](diagrams/introduction/05-tetrahedra.svg)

*Find the front square in both drawings. In TetA the blue diagonal runs from Earth to Lake. In TetB the orange diagonal runs from Thunder to Water. Dashed lines show edges hidden from view.*

We follow the coordinate convention of *Field Closure of the Tetrad*, Volume I. A digit 0 puts a coordinate at +1 and a digit 1 puts it at −1.

| Tip | TetA · even | TetB · odd |
|---:|---|---|
| 0 | Earth `000` | Heaven `111` |
| 1 | Wind `011` | Thunder `100` |
| 2 | Fire `101` | Water `010` |
| 3 | Lake `110` | Mountain `001` |

Each row pairs opposite tips. You can turn the cube any way you like and still tell the two sets apart. Multiply the three coordinates of a corner in the original frame. The product is +1 for TetA and −1 for TetB.

### 7. The solid they share

Put the two tetrahedra back into the same cube. Each of their eight tips sticks out beyond the other tetrahedron. The resulting star is called the **stellated octahedron**, also known as the *stella octangula*.

What shape would you hold if you kept only the material common to both tetrahedra?

![The blue and orange tetrahedra inside the same cube. Two close-ups show how the centre of the front square becomes one vertex of the shared teal octahedron.](diagrams/introduction/06-core.svg)

*Follow the circled point through all three drawings. It sits where the two diagonals of the front square cross. The white point on the dashed Earth–Heaven line marks the centre of the whole cube.*

Look at any square face of the cube. One diagonal is an edge of TetA. The other is an edge of TetB. They cross at the centre of the square. Repeat this on all six faces and you have the six vertices of the shared **octahedron**. It has twelve edges and eight triangular faces.

In GFD the centre is called the **Field Origin**. The model marks the Earth–Heaven diagonal as the **TIME axis**. On each tetrahedron the face opposite tip 0 is its TIME face. The line passes through the centres of both of those triangles.

The cube has four body diagonals. The decision to follow this one comes from marking the two parents. What a clock might actually measure along it is a question for the experiment.

### 8. Looking down the TIME axis

Hold the cube with Earth nearest your eye and Heaven directly behind it. The two parents appear at the centre. The six children arrange themselves around them.

![From Earth, Thunder, Lake, Water, Wind, Mountain and Fire ring a smaller hexagon of six core sites. Dashed diameters join complements.](diagrams/introduction/07-hexagon.svg)

*Follow the rim from Thunder to Lake to Water. A step changes one line. Going straight across the centre changes all three.*

The two families alternate around the rim. Take every second corner and you draw one triangle. Take the other three and you draw its partner.

The smaller hexagon joins the six vertices of the **inner octahedron**. Each appears halfway from the centre to a trigram. To see why, take a square face of the cube that contains Earth. Its centre lies halfway along a diagonal from Earth to a daughter. Looking down the axis brings Earth to the middle of the picture and leaves the midpoint halfway out. Three core sites are nearer to you and three farther away. A circuit of the inner rim steps between those two levels six times.

Remember those alternating steps. Near the end we will see how a current can keep going round in the same direction while the net flow between the two levels reverses.


## Part III · How to read a cube

### 9. A first Hadamard calculation

Put a little light at each corner. Suppose the four lights of TetA each give a reading of 5 and the four of TetB each give 1. If you stand far enough away to see only the average, you get 3.

Now set every light to 3. The average stays the same. Something visible up close has disappeared from the measurement. What else would you need to record to tell the two arrangements apart?

Try giving the blue corners a plus sign and the orange corners a minus sign before averaging. For the first arrangement you get 2. For the second you get zero. That second measurement is a **contrast**.

![Readings of 5 and 1 give a mean of 3 and a contrast of 2. Adding and subtracting recovers the readings.](diagrams/introduction/08-hadamard.svg)

*For this example every corner of a given colour has the same reading. Adding the contrast to the mean recovers 5. Subtracting it recovers 1.*

This is the idea behind a **Hadamard transform**. We make several readings of the same lights, changing the pattern of plus and minus signs each time.

If all eight lights can vary independently, two measurements will no longer do. Compare the left side of the cube with the right, the front with the back, and the top with the bottom. That gives three more useful patterns. Multiply any two of those sign patterns corner by corner to get three further comparisons.

We now have all eight. In the coordinates of the cube they are

$$
1,\quad x,\quad y,\quad z,\quad xy,\quad yz,\quad zx,\quad xyz.
$$

The first gives the mean. The last gives the contrast between our two tetrahedra. Any two different rows of signs agree at four corners and disagree at four. Their contributions to each other's readings cancel exactly. That is what **orthogonal** means here.

With all eight readings we can reconstruct all eight lights. This is one precise sense in which a record *closes*. The experiment we are building towards asks a further question. Can a changing field carry out such a read while it evolves?

[Work through the inversion in the companion, pages 10–12](GFD-Circulation-in-the-Octahedral-Core.pdf) · [The full Walsh–Hadamard calculation](HEXAGRAMS_AND_THE_CLOSURE_READ.md)

### 10. What the Chinese arithmetic triangle counts

Suppose you start with Earth below Earth, six broken lines. How many hexagrams can you make by changing exactly two lines?

There are six choices for the first and five for the second. Changing lines 2 and 5 gives the same result as changing 5 and 2. Divide by two and the answer is **15**.

Look for that number in the row just above the bottom of the triangle.

![The first eight rows of the arithmetic triangle. Row six reads 1, 6, 15, 20, 15, 6, 1. The next row has only odd entries.](diagrams/introduction/09-triangle.svg)

*Each interior number is the sum of the two above it. Follow 5 and 10 to the circled 15. Green marks odd numbers. Row six counts the ways to change zero through six lines. Its entries add to 64.*

This array is widely known as Pascal's triangle. In China, Yang Hui recorded the method in 1261, crediting an earlier tradition associated with Jia Xian. Zhu Shijie included a version in his *Jade Mirror of the Four Elements* in 1303. In the 1790s Jiao Xun explicitly connected the sixth power of a binomial with the hexagrams.

[See the Chinese diagram and its history](pascal-synthesis/README.md)

The next step belongs to the modern GFD investigation. Look at the last row of our drawing. Every entry is odd. Seven has an unusual convenience in binary. It is exactly the sum of the three weights 4, 2 and 1, so every number from zero through seven can be made by choosing a subset of those weights in just one way.

Now imagine four boxes, one for each tetrahedral tip. Give each of the three weights to a box. There are four choices each time, hence 64 possible assignments. If the weights all go to different boxes, their contents in descending order are 4, 2, 1 and 0. There are **24** such assignments, since the three weights have four, then three, then two choices.

For each assignment, ask how many ways seven individual objects could have been sorted to give those totals. The answer is the four-box counterpart of the 15 we found earlier.

$$
\frac{7!}{4!\,2!\,1!\,0!}=105.
$$

All 24 share that count. To distinguish them, keep the order of the boxes too.

### 11. Finding the Cauldron on a face

The four boxes have a natural label. Pair the bottom line of Wind with the bottom line of Fire, then pair the two middle lines, then the two top lines. The four possible pairs `00`, `01`, `10` and `11` name boxes 0, 1, 2 and 3.

| Line | Wind | Fire | Box |
|---|---:|---:|---:|
| Bottom | 0 | 1 | 1 |
| Middle | 1 | 0 | 2 |
| Top | 1 | 1 | 3 |

Read down the last column. Put the weight 4 in box 1, the weight 2 in box 2 and the weight 1 in box 3.

The Cauldron gives the word **123**. Box 0 is empty. Put its label last to make the ordered list `1230`. Swapping two labels reverses the orientation of a tetrahedron. We record that orientation with a sign, starting at plus for `0123`. Moving 0 from first to last takes three swaps, so the Cauldron has sign minus.

![The eight-by-eight table now shows twelve minus signs, twelve plus signs and forty blank squares. Two outlined cells are Wind below Fire and Wind below Lake.](diagrams/introduction/10-signs.svg)

*All 64 places are still present. The signs pick out the 24 assignments with three distinct boxes. The two outlined neighbours have opposite signs.*

How do those addresses fit on a tetrahedron? Give each face the number of its opposite tip. Join the midpoints of its edges to make four smaller triangles. Repeat inside each triangle. You now have **four faces with sixteen tiles apiece**.

![Face 0 divided into sixteen triangular tiles. The two highlighted triangles, A012 on the left and A013 on the right, are mirror images.](diagrams/introduction/11-face.svg)

*Face 0 is the TIME face. The two digits inside each tile give its first and second subdivisions. Channel 1 contains tiles 10, 11, 12 and 13.*

For our three distinct box labels, the empty box tells us the face. The first two digits tell us the subdivisions. On chamber A, the Cauldron therefore sits at **A012**. Wind below Lake gives the word `132` and sits across the line of symmetry at **A013**.

There is a rule that works even for repeated labels. Combine the three two-bit labels with **exclusive or**, written XOR. In each position equal bits give 0 and different bits give 1. For a word of three digits $c,u,k$, the face is $f=c\mathbin{\oplus}u\mathbin{\oplus}k$. Applying the same operation to $f,c,u$ returns $k$. This is why the conversion loses no addresses.

The Hadamard calculation now has a larger job. Hold two box labels steady and take sums and differences across the four choices of the third. Repeat for each of the three positions. These [three sweeps](HEXAGRAMS_AND_THE_CLOSURE_READ.md) let us read a pattern across all 64 tiles.

[Look up any hexagram in the 64-row table](pascal-synthesis/concordance.csv) · [See how the engine constructs the tiles](gfd-engine/reference/gfd64/model.py)

### 12. A cycle of three and a count of 21

Take Wind and Fire again. Compare their lines one by one. They differ at the first two places and agree at the third. The result of XOR is `110`, Lake.

Keep Fire, put Lake after it and repeat. After three steps you are back where you began.

![Wind and Fire at A012 lead to Fire and Lake at A031, then Lake and Wind at A023, then home.](diagrams/introduction/12-orbit.svg)

*In each box the lower trigram comes first. The second trigram becomes the first in the next box. These arrows change the address we read. No time has elapsed in the simulation.*

Only Earth below Earth stays fixed after one step. The other 63 addresses form 21 groups of three. Each group has a mean and two independent ways to depart from the mean. With complex amplitudes we can organise the two departures as waves that advance by a third of a turn in opposite directions.

That gives the full count **22 + 21 + 21**. The 22 includes the fixed address and the means of the 21 triples. Both senses of rotation have room in the register. Measuring which one a field occupies takes an experiment.

There is another way to examine the 22 unchanged readings. Separate the overall mean. The remaining 21 independent comparisons can be pictured as **gates**. Each gives positive weight to sixteen addresses and negative weight to the other 48, in proportions that cancel a uniform background. One gate singles out all sixteen tiles of the TIME face. Pulsing that gate prepares a very different field from pulsing A012 alone.

We can describe seven gates with a simple rule. Write three bits to say which of the three line pairs to include in an XOR sum. A gate picks out the addresses where that sum is zero. For example, `111` uses all three pairs. We have just seen that their sum is the face number, so this gate picks out face 0. Excluding the empty choice `000` leaves seven **binary labels**. The [full set of labels](gfd-engine/GATES34.md) also allows two more values at each position.

The traditional operation called *Cuo Gua* switches every line. Watch what happens when we apply it to the gates.

| Gate labels | Count | Effect of switching every line |
|---|---:|---|
| General labels outside the binary subset | 12 | Mixes the gate with rotating waves |
| Binary labels with an odd number of ones | 4 | Mixes the gate with rotating waves |
| Nonzero binary labels with an even number of ones | 3 | Leaves the gate unchanged |
| Two special labels outside the binary subset | 2 | Leaves the gate unchanged |

A second operation, *Zong Gua*, turns the whole figure upside down. Each of the two special gates in the last row survives both operations unchanged. Their difference gives us a way to recognise the signs we found in the Chinese triangle.

Here is where the numbers **21, 17 and 13** enter. Count all the gates and you get 21. Set the four odd binary gates aside and you have 17. Give those four a minus sign instead and the signed sum is 17 − 4 = 13. Assigning them weight $s$ gives $17+4s$, the value of the GFD coupling polynomial $1+sK+K^2$ at $K=4$.

This calculation tells us what the choice of weights does. Whether the field itself chooses those weights is a separate question.

[The 21 gates](tetrix-gates/README.md) · [Cuo and Zong](gfd-engine/CLASSICAL36.md) · [Why different 21-dimensional spaces need care](gfd-engine/SYNTHESIS35.md)

### 13. A walk driven by the digits of π

Eight corners suggest a counting system with eight digits. In base eight, π begins `3.11037552…`. Start at corner 3. Add each fractional digit in turn, wrapping round after 7. The first four moves take us through

$$
3\longrightarrow4\longrightarrow5\longrightarrow5\longrightarrow0.
$$

Every consecutive pair gives a hexagram. Even a zero digit records a visit. This walk uses ordinary addition with carries. Our cycle of three used XOR.

The walk gives us a practical puzzle. Suppose a steady current is flowing along the twelve edges of the octahedron. We know how much enters or leaves at each vertex. How many readings do we need before we can work out the current everywhere?

![At steps 40, 41, 99 and 332 the walk has visited 27, 28, 46 and 64 distinct hexagrams respectively.](diagrams/introduction/13-walk.svg)

*A full bar represents all 64 addresses. At step 41, less than half the bar is filled, yet we can already recover the current on every bond of a frozen field.*

The 24 signed addresses name the two directions of each of twelve bonds. At step 40 there is still an unseen triangle. A current could go round Wind, Fire and Lake without changing any measurement we have made. At **step 41** the walk reads Wind to Fire. There is our Cauldron again. The last hidden loop is broken. Conservation now lets us solve for the missing currents.

Directly visiting all twelve bonds takes 99 steps. Visiting every hexagram takes 332. If the current changes while we read, the early measurements may already be out of date by the time we finish.

The [comparison walks](gfd-engine/WALK32.md) include faster routes. A related [study of the Bailey–Borwein–Plouffe formula](BOOK_OF_CHANGES_AND_PI.md) asks why four particular trigrams occur in a base-sixteen expression for π under this numbering. Neither result establishes a physical clock. In the pulse experiment below, the digits of π never enter the equations of motion.


## Part IV · When the geometry begins to move

### 14. One pulse on one triangle

Imagine tapping a drum once. The tap ends almost immediately. What you hear afterwards depends on where you struck it and how the rest of the skin responds.

In the [GFD Field Lab](gfd-engine/README.md) we can make an equally simple preparation. Give tile A012 a single real amplitude of one. Leave every other tile and every point in the core at zero. Let the system evolve without further taps.

The version used here has **64 surface amplitudes on TetA, 64 on TetB and six in the shared core**. In all, the solver advances 134 complex numbers. The six extra values tell us what happens at the vertices of the octahedron. They replace the four central readings used in the earlier 132-coordinate model.

Think of each amplitude as a clock hand whose length can also change. The square of the length measures the power stored at that site. The angle is called its *phase*. Two hands can have the same length and point in different directions.

The difference in angle helps decide which way power crosses a bond. For the twelve bonds inside this core, two hands pointing the same way give zero current. At fixed lengths a quarter turn gives the largest current. Exchange the hands and the current reverses.

At the instant of the tap, every current is zero. As the field evolves, the hands acquire different lengths and phases. The solver keeps track of the total power, including power that leaves one chamber, spends time in the core and reaches the other chamber.

[Equations of the six-site model](gfd-engine/CORE31.md) · [How the experiment was run](core-circulation/time-pulse/README.md)

### 15. Which way will the core turn?

Move the tap one tile, from A012 to its mirror A013. Use exactly the same initial power. Watch the **axial moment** $M$, a signed sum that measures how strongly the currents turn about the TIME axis.

![The solid A012 curve and dashed A013 curve peak at model time 0.58, with axial moments of about +0.0166 and −0.0166.](diagrams/introduction/14-mirror.svg)

*Reflection reverses the turn. Both runs begin with zero current. Positive means anticlockwise as seen from Earth.*

The signs in the Chinese triangle calculation now make a prediction we can test. Among the sixteen tiles on this face, exactly six have a nonzero Pascal sign. In the [sixteen-launch survey](core-circulation/time-pulse/summary.csv) those same six produce a measurable axial moment. With our viewing convention the first large peak has the opposite sign to the Pascal label.

There is a surprise if we go looking for the clearest picture of circulation. The first positive peak looks like the obvious place to stop the simulation. Look closely at the arrows.

![At time 0.58 five of twelve arrows oppose the overall turn. At 53.05 all twelve agree, although the total moment is slightly smaller.](diagrams/introduction/15-bonds.svg)

*This is the smaller hexagon from the view down the TIME axis, enlarged with the same side facing you. Filled dots mark the nearer triangle and open dots the farther one. Thicker arrows mean stronger currents on the same scale in both pictures. Only the six dots are sites.*

At time 0.58 three rim currents and two triangle currents run backwards. A few strong currents outweigh them. At 53.05 the total moment is slightly smaller, yet every arrow agrees.

We also check the phase around each closed path. Add the shortest signed angle from one hand to the next until you get back to the start. A sum of 360 degrees gives one complete turn, or **winding number one**. At 53.05 the rim and both triangles pass this test together.

[Watch the arrows during this interval](core-circulation/time-pulse/TIME-pulse.mp4)

### 16. Does the current pass through the waist?

A turn around the axis and a flow along it are two different things. To measure the second, go back to the six steps around the rim. Three climb from the lower triangle to the upper one. Three descend. Add the rising currents and subtract the falling currents.

The single tap produced two brief intervals when all twelve arrows and all three windings agreed. Here is one reading from each.

![Net current between the two triangles is positive 0.007180 at time 53.05 and negative 0.000114 at 76.18.](diagrams/introduction/16-waist.svg)

*Seen from the side, the six dashed bonds connect the two triangles. Subtract Down from Up to get the net current. The central arrow shows its direction. The field turns anticlockwise in both intervals.*

In both examples, power enters the core from A and leaves towards B. How can the internal current reverse? Each chamber can reach both triangles. The core can also store power and release it later. Measuring only the inlet and outlet would have missed the reversal.

The solver recorded 32,001 samples over 80 units of model time. The full test passed at 28 consecutive samples in the first interval and 17 in the second. A separate integration reproduced both intervals. Turning off the nonlinear contact force also gave brief alignments, at different times. Interference between waves is enough to produce a short episode.

![Six measured sites with twelve bonds beside a proposed hourglass with dashed spiral curves.](diagrams/introduction/17-hourglass.svg)

*The solver supplies a field value at each of the six dots on the left. The spiral curves on the right illustrate a hypothesis about the space in between.*

A real test of the **hourglass vortex** would need measurements at several heights and radii. We would want to see the flow narrow towards the waist, cross it and widen again. We would also need to establish how long it persists. The [long runs on a prepared background](core-circulation/tank/README.md) found transfer in both directions.

[All 45 passing samples](core-circulation/time-pulse/waist.csv) · [Independent solver checks](core-circulation/time-pulse/verified.txt) · [Tests across neighbouring cells](core-circulation/drain-audit/README.md)

### 17. Can a local clock tell us about gravity?

Suppose a region of the field takes longer to complete a cycle when it holds more information. Could another part of the field detect that delay? Could the difference in rates from place to place account for an attraction?

These questions motivate the GFD work on time and gravity. There is a particular difficulty in designing the experiment. A clock can slow down simply because something has disturbed its mechanism. A gravitational explanation should tell us what different clocks at the same place will have in common.

In one [TIME-face experiment](gfd-engine/TIME33.md), two ways of measuring phase gave rates of 1 and about 0.87 relative to their unloaded values. Only the second measurement involved a loaded contact. The split could appear before a vortex formed. In a [separate probe test](gfd-engine/ACCELERATION33.md), the changes in acceleration of two weak probes even had opposite signs at the same instant.

There is a promising piece of algebra in the [oscillator research](gfd-engine/AQUAL23.md). Two oscillator constructions give the same response $x/(1+x)$ to a local drive $x$. This function also appears in a version of AQUAL, a theory that relates a gravitational field to its source.

The link suggests a test. Enclose a steady source in two imaginary surfaces, one inside the other. If the space between them contains no further sources, the total outward flow measured according to the AQUAL law should be the same through both surfaces. In an [83-cell calculation](gfd-engine/AQUAL35.md) a calibrated steady source passed. For the evolving clock signal, the mean outer reading was only **17.3%** of the inner one.

The result leaves a specific question for the next experiment. Is there a quantity built from the field that gives consistent readings on both surfaces and predicts the motion of different probes?

The [proposed calculation of Newton’s constant](gfd-engine/SYNTHESIS35.md) faces a related test. A specially constructed coupling gives the 21-fold product and the ratio 17/13. The field still has to select the required strength of that coupling and produce a common acceleration. The current simulations establish neither.

## Part V · Explore the research

### 18. Where to go next

If you try just one experiment, compare the two neighbours in the [launch table](core-circulation/time-pulse/summary.csv). Look for A012 and A013. Their first peaks arrive together. Their signs are opposite. You can trace the difference all the way back to the positions of two lines in the book.

| I would like to… | Start here |
|---|---|
| Read the illustrated account | [*Circulation in the Octahedral Core* · 49 pages](GFD-Circulation-in-the-Octahedral-Core.pdf) · [Proof edition](GFD-Circulation-in-the-Octahedral-Core-With-Proofs.pdf) |
| Find the newest result | [DDEE research brief and study index](DDEE/README.md) |
| See the geometry move | [Download the offline viewer](core-circulation/GFD-Stellated-Core.html) and open it locally. It starts with a prepared rotating wave. The spiral guide is optional. |
| Repeat the single tap | [Code, data and film](core-circulation/companion/GFD-Companion-Data.zip) · [Instructions](core-circulation/time-pulse/README.md) |
| Follow the mathematics | [Chinese triangle](pascal-synthesis/README.md) · [Finite fields](ICHING_FINITE_FIELD_RECIPROCITY.md) · [Orientation](ORIENTATION_CHARACTER_AND_SEED_DUAL.md) · [Three snapshots](DENSITY_REGISTER_AND_THREE_SNAPSHOT_THEOREM.md) |
| Compare the physical proposals | [Two-mode throat](gfd-engine/SCHUR35.md) · [Field equation](core-circulation/action-check/README.md) · [Charge and mass](core-circulation/source-audit/README.md) · [Paper IV mass check](gfd-engine/PAPER31.md) |
| Check a calculation | [Experiment guide](core-circulation/README.md) · [Engine archive](gfd-engine/ARCHIVE.md) · [Diagram source](scripts/illustrate_readme.py) |

---

*The traditional figures and their names come from the Book of Changes. The coordinates, the measurements and the proposed connection to gravity belong to the modern GFD investigation.*
