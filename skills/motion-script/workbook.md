# The writing desk

Choose the nearest example by the decision you need to make. Read it once as a listener, then read its editorial notes. Borrow the underlying writing move and develop a different premise for a new assignment.

| Case | What to study |
| --- | --- |
| [One vote for the goose](examples/the-goose-ballot.md) | Split the votes across three roles and let a signed ticket pay off the first image. |
| [Finder's reward](examples/the-reward-ball.md) | Establish a contest rule, race two visible actions, then reveal the inscription. |
| [The family soup](examples/the-family-soup.md) | Use interruptions to raise the price of something the other character would give away. |
| [The carousel reporter](examples/the-carousel-reporter.md) | Plant a brass pole in a photograph. Give a second laugh after the mystery is solved. |
| [Half an hour of rain](examples/half-an-hour-of-rain.md) | Pay off a false rainstorm while keeping a customer's real motive open. |
| [The gentleman with the motor](examples/the-ferry-motor.md) | Thread a mechanical reveal and a social reversal through one crossing. |
| [The yellow copy](examples/the-yellow-copy.md) | Turn an order pad into both the solution and the final joke. |
| [The broken record](examples/the-broken-record.md) | Use a repeated cough to carry the listener across two time periods. |
| [The seventh shape](examples/seven-shapes.md) | Turn a seven-piece rule into a prediction the listener can make. |
| [Cutting the Cardiff Giant](examples/the-giant-edit.md) | Compare three editorial passes and recover the physical details a hard trim lost. |
| [The lift bell](examples/the-lift-bell.md) | Let a first-person observer discover a hidden set from inside it. |
| [Costume call](examples/costume-call.md) | Build a fair CARRY / ROLL decision and write the first lines of both continuations. |
| [The missing minute](examples/what-if-the-clock-skipped.md) | Change one condition in a familiar place and trace its human consequence. |

For an additional complete before-and-after exercise, use [the export-folder cold edit](examples/edit-from-draft-to-recording.md). It includes three quoted problems, replacements and a final voice-over.

Read [five studio recording scripts](examples/studio-recording-library.md) to hear how these methods were used in the original English copy for Tetris, Sonic, touchscreens, Pac-Man and claw machines. Each script includes an editorial note. Historic loop and follow endings remain audible in this collection.

## Worksheets

- [Pitch and hook sheet](templates/pitch-and-hooks.md) for angles, competing openings and evidence.
- [Production brief](templates/production-brief.md) for voice-over, word cues and timing.
- [Editor handoff](templates/editor-handoff.md) for independent reading and fixes.
- [Interactive chapter](templates/interactive-chapter.md) for the world rule, two costs and the next openings.

## Optional timing tool

Copy only words the voice will actually say into a UTF-8 text file. Spell out spoken numbers and remove role labels, directions and notes. From the skill folder, run the bundled [word counter](scripts/script_clock.py) with Python 3. Replace 150 with the speaker's measured words per minute and 45 with the requested ceiling.

```sh
python scripts/script_clock.py recording.txt --wpm 150 --limit 45
```

The result gives a word count, an estimated read and the number of words above budget. It counts contractions as one word and splits hyphenated terms. The recorded take remains the authority for timing.
