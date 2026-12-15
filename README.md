# Groove

Groove is a platform for creating mashups from existing audio. It analyses songs, finds sections that may work together, arranges and processes them, and generates an actual mashup that can be previewed, edited and exported.

The idea is to help people turn a musical idea into a mashup without having to manually handle every technical step in professional audio-editing software.

## What Groove does

- Analyses tempo, beats, key, energy and song structure.
- Finds useful sections from different parts of songs.
- Compares possible combinations and explains why they may work.
- Arranges sections, aligns beats and creates transitions.
- Renders an actual audio file that can be previewed and exported.
- Shows the arrangement on a graphical timeline for basic editing.

Groove works with existing music. It is not intended to generate new music.

## Project documents

- [Software Requirements Specification](docs/SRS.pdf)
- [Research](docs/research.md) — problem, existing tools, audience, library research and copyright considerations.
- [Technical Approach](docs/technical-approach.md) — audio pipeline, current technology choices and areas still being explored.

## Current state

Groove is in the research and early development stage. Librosa is the current choice for the initial audio-analysis pipeline. Other tools and architecture choices are still being evaluated, and the documents distinguish current decisions from things that have not been tested yet.

## Audio and licensing

Only use audio that is permitted for the intended processing and use. Do not commit copyrighted source tracks or unlicensed mashup exports to the repository. The research document contains the current copyright and licensing findings.
