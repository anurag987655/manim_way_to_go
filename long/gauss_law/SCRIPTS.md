# Narration scripts — Gauss's Law, a Visual Introduction

One script per clip, in render order. The clips are silent; this is the voice-over
recorded separately. Beat times are approximate in-points that line up with the
captions and reveals of the 1080p60 render at the default `GL_PAUSE_SCALE=1.25`
(total ≈ 10:05). Legitimate pauses are left for the camera orbits and long holds,
so you don't need to fill every second with speech.

## Scene 1 — Recalling Field and Flux Density · `01_recall_field_and_d.py` (54.8 s)

**[0:00]** Before we begin, a quick recall. A positive charge produces an electric
field **E** that points radially outward in every direction — and it fills the
space around it.

**[0:09]** Turn the charge negative, and that same field points inward instead.
The length of each arrow tells us the strength: close to the charge the field is
strong, farther out it's weak, falling off as one over r squared.

**[0:28]** In free space we can write the flux density **D** as epsilon-naught
times **E**. It's the same field, just measured in a way that counts field per
unit area. From here on, we'll follow **D**.

**[0:36]** Now look at one small patch of an imaginary surface. A bundle of **D**
arrows crosses it. But a surface doesn't care about the whole arrow — only the
part pointing straight through it. Tilt the patch, and the arrows that graze it
stop counting.

**[0:45]** The flux through the patch is **D** times cosine theta times d**S**:
the component of **D** along the outward normal. Keep that picture in mind —
it's the whole story.

## Scene 2 — Does the Total Flux Change? · `02_expanding_sphere.py` (47.5 s)

**[0:00]** Here's our first question. Suppose we surround a charge with a closed
surface — and then keep making that surface bigger. What happens to the total
electric flux through it?

**[0:08]** Notice the violet arrows first. The **D** field is everywhere, and it
fills the whole volume: long arrows near the charge, shorter ones farther out.
Now we drop a sphere into that field, and count the places where **D** crosses
it. Twenty crossings.

**[0:21]** Watch what happens as the sphere expands. It grows right through a
field that never changes. The crossings stay at twenty. The field is weaker out
here — **D** falls as one over r squared — but the area has grown as four pi r
squared. Those two effects cancel exactly: density down, area up, product
constant.

**[0:38]** So the answer: the total flux does not change, as long as the enclosed
charge stays the same.

## Scene 3 — Does the Size or Shape Matter? · `03_shape_of_surface.py` (47.8 s)

**[0:00]** Second question. Does it matter what kind of closed surface we choose —
its size, or even its shape?

**[0:08]** Again, **D** fills all of space before any surface appears. We'll put
four different closed surfaces into that same field. Each time, twenty ochre
markers track where the field crosses the surface.

**[0:16]** Grow the sphere. Bigger surface, more spread-out field — still twenty
crossings. Now morph it into a cube. Still closed, still the same charge inside,
still twenty. Now an irregular blob, with no symmetry at all. Nothing leaks out;
the tally doesn't move.

**[0:38]** So the total flux depends on the net charge enclosed — not on how big
the surface is, and not on its shape. Any closed surface around the same charge
gives the same answer.

## Scene 4 — Can We Measure the Enclosed Charge? · `04_flux_and_enclosed_charge.py` (79.6 s)

**[0:00]** Third question. If we can measure the total flux through a closed
surface — and we now know it doesn't depend on the surface — can we use that to
find the charge inside? Can we go backwards, from flux to charge?

**[0:08]** Here the charge is deliberately off-centre, so the field meets the
surface at all sorts of angles. That's the general case, and it's what makes the
dot product matter.

**[0:19]** Let's read the statement piece by piece. The circle on the integral
means we add contributions over a complete closed surface, S. The first symbol
is **D**, the flux density at every point of that surface. Next is d**S**, the
outward area vector of one tiny patch.

**[0:31]** On this patch you can see the angle theta between **D** and the
outward normal. Only the component of **D** along that normal contributes —
**D** cosine theta d**S**.

**[0:44]** The close-up shows it clearly: project the **D** arrow onto the normal
direction. The dashed drop is the part that doesn't cross.

**[0:59]** Now add up **D** dot d**S** over every patch of the closed surface.
All those signed contributions — positive where **D** leaves, negative where it
enters — sum to one thing: the net charge enclosed.

**[1:07]** So yes. The signed total outward flux through any closed surface
equals the net charge inside it. Measure the flux, and you've measured the
charge.

## Scene 5 — Gauss's Law, Written Precisely · `05_formal_statement.py` (46.5 s)

**[0:00]** We can now write the law precisely. On the left, a closed surface S —
every d**S** on it points outward. On the right, the charge enclosed inside.

**[0:12]** Read the symbols one at a time. The loop, the integral over S, means
any closed surface — it doesn't have to be a sphere. d**S** is the outward-facing
area of a small patch. Q enclosed is the net charge inside only — charges
outside don't appear here. And there's no epsilon-naught in the equation,
because **D** already contains it.

**[0:38]** That's Gauss's law. The flux of **D** out of any closed surface equals
the net charge that surface encloses. Nothing more, nothing less.

## Scene 6 — What About Charges Outside? · `06_external_charges.py` (72.7 s)

**[0:00]** Fourth question. What about a charge sitting outside the surface?
Surely that must change the flux somehow?

**[0:08]** Here's one charge inside our closed surface and another outside it.
The outside charge sends field lines right through the surface. But look: every
line that enters must also leave. Where it enters, **D** points against the
outward normal, so that crossing counts negative. Where it leaves, **D** points
with the normal, so that crossing counts positive. Equal numbers, opposite
signs.

**[0:28]** Three inward crossings, three outward crossings — the net contribution
from the outside charge is zero.

**[0:37]** So the right-hand side is not the total charge in the room. Writing Q
total equals q plus the outside charge would be wrong. Only the enclosed charge,
q, survives.

**[0:47]** Dim the outside story and look just at the charge inside. Its flux adds
up to q. Zero from outside, plus q from inside, gives a total flux of q.

**[1:05]** Which is exactly what the law says: the flux depends only on the
enclosed charge — never on charges outside.

## Scene 7a — A Sphere for a Point Charge · `07a_spherical_surface.py` (53.9 s)

**[0:00]** Fifth question — and the practical one. How do you choose a surface
that's actually useful? Let's start with a point charge, right at the centre of
a sphere.

**[0:08]** Around a point charge, **D** points radially outward. On a sphere
centred on that charge, every patch is perpendicular to **D**, and the strength
of **D** is the same everywhere on the surface.

**[0:24]** Because **D** and d**S** are parallel, there's no angle factor to
carry: **D** dot d**S** is just D d**S**. And because the magnitude of **D** is
constant, we can pull it out of the integral.

**[0:30]** The whole surface integral becomes **D** times the area of the sphere,
four pi R squared — equal to the charge enclosed.

**[0:32]** Notice the faint larger sphere. Farther out, the same total flux is
spread over more equal-area patches — the count grows as R squared — while each
**D** arrow is shorter, because **D** falls as one over R squared. The extra area
and the weaker field cancel. That's what makes this surface convenient: a hard
integral turned into a multiplication.

## Scene 7b — A Cylinder for a Line of Charge · `07b_cylindrical_surface.py` (54.6 s)

**[0:00]** Now a different source: a long line of charge. Its field points
radially away from the line, so the matching surface is a coaxial cylinder.

**[0:10]** The cylinder has two kinds of face. On the curved side, **D** pierces
the surface head-on — **D** is parallel to d**S**. On the two flat caps, **D**
runs along the surface: at ninety degrees to d**S**. So the caps contribute
nothing at all.

**[0:36]** Watch the wider cylinder. For a line charge, the side area grows only
in proportion to r, so there are more equal-area side patches — and **D** falls
as one over r. Not one over r squared: that's the point-charge law. Area up,
field down, flux unchanged.

**[0:44]** So only the curved side survives the integral: **D** times two pi r L,
equal to the charge enclosed. Again, the right surface has turned the integral
into arithmetic.

## Scene 7c — A Pillbox for a Charged Sheet · `07c_pillbox_surface.py` (62.9 s)

**[0:00]** Third source: a large, uniformly charged sheet. **D** leaves the sheet
perpendicular to it — straight out of both faces. The matching surface is a
small cylinder, a pillbox, straddling the sheet.

**[0:16]** On the two flat caps, **D** pierces head-on: **D** is parallel to
d**S**. On the curved side, **D** runs along the face — perpendicular to d**S**
— so nothing crosses it. Only the caps contribute.

**[0:41]** Make the pillbox wider. The caps now hold more equal-area patches, but
**D** from an infinite sheet doesn't weaken with distance — the arrows keep
their length. That's different from the point and line cases. More area, same
field.

**[0:48]** So the integral reduces to two D A — one A for each cap — equal to the
enclosed charge, which is sigma times the area of sheet inside the box. Once
more: pick the surface to fit the field, and the integral collapses.

## Scene 8 — Why Symmetry Matters · `08_symmetry.py` (54.3 s)

**[0:00]** One last idea, and it ties everything together. Same charge, two
different closed surfaces.

**[0:06]** On the sphere, **D** meets the surface head-on and its magnitude is
the same everywhere. So the integral collapses: **D** times the area.

**[0:18]** On the irregular blob, **D** crosses at an angle — and that angle
changes from point to point, as does the strength of **D**. The law still holds.
But no shortcut appears; you're stuck with the full integral.

**[0:33]** Here's the point. Gauss's law is true for every closed surface.
Symmetry is what turns it into a tool. So choose the surface that matches the
symmetry of the field — and suddenly the integral becomes a multiplication.

## Scene 9 — Gauss's Law in Three Lines · `09_transition.py` (28.2 s)

**[0:00]** Let's finish with three lines.

**[0:03]** One: flux counts the field crossing a closed surface. Two: only the
enclosed charge changes the net flux. Three: symmetry turns the integral into a
multiplication.

**[0:14]** And the statement itself: the flux of **D** out of any closed surface
equals the net charge enclosed.

**[0:23]** Next time: using Gauss's law to find fields.
