# Design: The Worst Excuse for Replying k to a Three-Paragraph Message

## The brief
Someone poured their heart into three paragraphs. You replied: k.
One line only, up to 280 characters. Absurd, dramatic or painfully
honest, but it has to land like a punchline. An AI judge compares
entries two at a time and picks the funnier excuse. Specific, vivid
excuses beat generic ones. Judge criteria, most important first:
on-topic, funnier (sharper comic payoff), specific (concrete detail),
vivid (sharp memorable scene), punchline (setup twists to a funny
final beat in one line).

## Candidates considered
- A (chosen, 129 chars): "I read all three paragraphs in the shower, tried to reply with wet hands, and my phone heroically registered a single dripping k."
- B (129 chars): "I typed a three-paragraph reply back, realised it was longer than your message, and deleted everything except the k out of spite."
- C (123 chars): "I drafted the perfect reply, then my thumb cramped on paragraph two and outsourced the rest of my feelings to the letter k."
- D (91 chars): "I meant to send a voice note, but I sighed so hard my phone transcribed my whole soul as k."
- E (121 chars): "I read your message twice, cried once, and then my phone died at 1%, leaving k as my entire emotional will and testament."

## Why A wins
- Specific: shower, wet hands, one dripping k — concrete details, not
  generic excuse-making.
- Vivid: a sharp, memorable scene in a few words; the reader can see it.
- Punchline: the setup (earnestly reading all three paragraphs) twists
  at the end — the phone "heroically" registering a single dripping k.
  "Heroically" sells the joke: the phone tried its best and failed.
- Painfully honest in spirit (I really did read it) while absurd in
  mechanism, so it scores on two of the brief's three tones at once.
- Premise the field is unlikely to use: no dead battery, autocorrect,
  pet on the keyboard, alarm, or traffic. B is strong too (spite twist)
  but has no scene; C leans on a body gag with a weaker final beat;
  D is short and sweet but less vivid; E's dead-battery premise is the
  most likely cliché in the field.

## Premises deliberately avoided
Dead battery / 1%, autocorrect, cat/dog on the keyboard, alarm,
traffic, "I was busy", toddler/biscuit (used by our own late-again
entry), phone falling in water (too close to the shower scene would
still be a different joke, but kept out to stay distinct).

## Local validation
- `python3 main.py` with MAKEFUN_OUTPUT_DIR set writes exactly the
  chosen line to entry.txt: one line, 129 chars, UTF-8, passes the
  1-280 gate.
- Standard library only (`os`); no network, no files read outside the repo.
