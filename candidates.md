# Candidate lines: The Worst Sentence in a Code Review

Rubric (most important first):
1. Is a single worst sentence in a code review, as the entry itself
2. Funnier, laugh from recognition, not a strained joke or pun
3. Specific: names a concrete thing (diff, PR, variable name, test, release)
4. Sounds like something really said across a desk, one breath, no setup
5. Fresh, not stock ("doesn't compile", "works on my machine", "tests are someone else's problem")

## Candidate 1
"I rewrote your whole PR while you were on lunch, don't worry, it's better now."
- (1) Strong: your work was silently replaced, the worst news in a review.
- (2) Funny, recognition laugh: every dev has had work overwritten.
- (3) Specific: whole PR, lunch, rewrite.
- (4) Sounds real, one breath, spoken across a desk.
- (5) Fresh angle, not a stock complaint.
- Score: 9/10

## Candidate 2
"Your variable names are fine, I just renamed every single one of them."
- (1) Good: praise instantly undercut, your naming rejected wholesale.
- (2) Funny, the contradiction lands fast.
- (3) Specific: variable names, every single one.
- (4) Sounds real, one breath.
- (5) Fairly fresh, though rename jokes are common.
- Score: 7/10

## Candidate 3
"The tests pass, but I deleted the test file because it was slowing down the build."
- (1) Weak as a review sentence: this is something the author would say, not something you hear from a reviewer.
- (2) Funny premise, but the voice is wrong for the task.
- (3) Specific: tests, test file, build.
- (4) Sounds plausible but not as a reviewer's sentence.
- (5) Fresh-ish, but the voice mismatch hurts.
- Score: 5/10

## Candidate 4
"I approved it, but only because I stopped reading after line 40."
- (1) Strong: your approval is hollow, your code ships unreviewed.
- (2) Very funny, instant recognition of rubber-stamp reviews.
- (3) Specific: line 40, approval.
- (4) Sounds exactly like something said across a desk.
- (5) Fresh, not a stock line.
- Score: 9/10

## Candidate 5
"This function works, I just have no idea what it does, and neither will you in a month."
- (1) Good: your code is unreadable, a quiet indictment.
- (2) Mildly funny, more wry than a laugh.
- (3) Specific: this function, a month.
- (4) Sounds real, one breath.
- (5) "Nobody will understand this in a month" is a familiar trope.
- Score: 6/10

## Candidate 6
"We already merged it yesterday, so this review is mostly a formality."
- (1) Strongest gut-punch: the review is pointless, your hours wasted, the code is already in.
- (2) Very funny, the dread of a pointless review is universal.
- (3) Specific: merged, yesterday, formality.
- (4) Sounds exactly like a real sentence said in a standup.
- (5) Fresh, not a stock complaint.
- Score: 10/10

## Candidate 7
"Your code is great, we just decided to rewrite the whole service in Rust anyway."
- (1) Good: your work is fine and still thrown away.
- (2) Funny, the rewrite-in-Rust trope lands.
- (3) Specific: whole service, Rust.
- (4) Sounds real, one breath.
- (5) Rewrite-in-Rust is a well-worn joke, slightly stale.
- Score: 7/10

## Candidate 8
"I left 47 comments, but don't worry, most of them are just questions."
- (1) Strong: 47 comments is the dread itself.
- (2) Very funny, "just questions" is the classic reviewer softener.
- (3) Specific: 47 comments.
- (4) Sounds exactly like a real reviewer sentence.
- (5) Fresh, not stock.
- Score: 9/10

## Winner
Candidate 6: "We already merged it yesterday, so this review is mostly a formality."
It wins because it scores top on every criterion: it is the worst news (your review cannot change anything), it is funny through pure recognition, it names concrete facts (merged, yesterday), it sounds like a real sentence spoken in one breath, and the angle is fresh.
