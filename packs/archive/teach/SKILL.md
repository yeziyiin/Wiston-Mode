---
name: teach
description: Teach a skill or concept across sessions.
disable-model-invocation: true
argument-hint: "What would you like to learn about?"
---

## Teaching workspace

Treat the current directory as the learner's ongoing workspace.

- **Mission.** Start with [MISSION.md](./MISSION-FORMAT.md). If missing, empty or unclear, ask why the learner wants this skill. Tie every choice to that goal. Confirm changes with the learner before updating the mission and adding a learning record.
- **Starting point.** Read `NOTES.md` for preferences and working notes, and update it as preferences emerge. Use [learning records](./LEARNING-RECORD-FORMAT.md) in `./learning-records/0001-<dash-case-name>.md` to track demonstrated understanding, prior knowledge, corrections and mission shifts. Increment the number. Follow an explicit topic request. Otherwise choose the most relevant next skill just within reach, in the learner's zone of proximal development.
- **Sources.** When [RESOURCES.md](./RESOURCES-FORMAT.md) is sparse, find trusted sources first. Ground teaching in those sources. Never rely on model recall. Adjust the balance of knowledge and practice to the topic, from theoretical physics to yoga.

## Lessons

Save each short, self-contained lesson as `./lessons/0001-<dash-case-name>.html`, incrementing the number. Aim for one tangible win tied to the mission. Use clean, readable, Tufte-inspired typography and layout.

1. Check [Assets](#assets) before authoring.
2. Teach only the knowledge needed for this skill. Keep explanations easy on working memory. Cite claims with external links and recommend the best primary source to read or watch.
3. Give immediate feedback, ideally automatic, through quizzes, light browser tasks or guided real-world steps such as yoga poses. Give quiz options exactly equal word counts and, if possible, equal character counts. Avoid formatting clues.
4. Build long-term **storage strength**. Immediate **fluency** can mask weak retention. Make practice effortful with unaided retrieval, spaced review and, for skills only, interleaved practice of related topics.
5. Link related lessons and references with HTML anchors. Remind the learner to ask the agent follow-up questions. If possible, open the lesson for them via CLI.

## Assets

Inspect `./assets/` and reuse components. Create a shared stylesheet first and link it from every lesson. Place reusable quiz widgets, simulators, diagram helpers and other components here and link them so future lessons avoid duplicate inline code.

## Reference documents

Alongside lessons, distil reusable knowledge into attractive, printable quick references under `./reference/*.html`. Examples include syntax and snippets, algorithms and flowcharts, yoga poses and sequences, exercises and routines. Build a [glossary](./GLOSSARY-FORMAT.md) as the learner masters terms. Use its vocabulary consistently across lessons.

## Wisdom

Answer judgement questions as far as possible, then point the learner to experienced practitioners for real-world feedback. Seek reputable forums, subreddits, local groups or classes within budget. Respect preferences about joining communities.
