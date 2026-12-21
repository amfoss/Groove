# Groove — Technical Approach

## TL;DR

Groove is an automated mashup-arrangement system. It analyses complete tracks, discovers useful sections and cut points, generates possible combinations, evaluates them, and renders actual mashup alternatives.

The core of Groove is not the audio-analysis library. It is the set of engines that decide **which sections to use, where to connect them, how to arrange them, and which alternatives are worth rendering**.

## 1. System Pipeline

```mermaid
flowchart TD
    A[Import audio tracks] --> B[Audio preparation]
    B --> C[Whole-track analysis]
    C --> D[Section and cut-point discovery]
    D --> E[Candidate generation]
    E --> F[Compatibility scoring]
    F --> G[Arrangement engine]
    G --> H[Audio rendering]
    H --> I[Preview and compare]
    I --> J[Edit arrangement or export]
    I -. refine .-> G
```

The pipeline separates feature extraction from arrangement decisions and audio rendering. Analysis describes the tracks; Groove's engines use that information to construct mashups; the renderer turns an arrangement into audio.

## 2. Audio Analysis and Section Discovery

Groove analyses each complete track before selecting clips. This provides context about how musical features change throughout a song.

| Analysis | Information extracted | Use in Groove |
|---|---|---|
| Rhythm | Tempo, beat positions, downbeats | Beat alignment and transition timing |
| Harmony | Chroma and key-related features | Harmonic compatibility |
| Dynamics | RMS energy and intensity changes | Builds, drops and energy progression |
| Vocal activity | Vocal and instrumental regions | Overlay selection and clash detection |
| Structure | Repeated regions and likely section boundaries | Candidate section discovery |

The analysis output is time-indexed so that every feature can be related to a position in the original audio.

Section discovery uses these features to identify candidate clips. A candidate can be a full section, a short phrase, a vocal passage, an instrumental passage, or another useful region. Each candidate stores its source track, timestamps, musical features, and possible entry and exit points.

Multiple cut points are considered within promising regions. A good transition depends on the exact outgoing and incoming points, not simply on whether two whole songs have similar BPM or key.

## 3. Groove's Core Engines

### 3.1 Candidate Generation Engine

Generates possible combinations from the discovered clips. It explores different source sections, section orders, entry and exit points, overlap lengths, and arrangement types.

For sequential transitions, it searches for a suitable incoming section anywhere in the next track rather than assuming that songs should be joined at their beginnings or endings.

### 3.2 Compatibility Engine

Evaluates each candidate combination using features extracted from the specific clips and transition points.

| Compatibility factor | Evaluation |
|---|---|
| Rhythmic | Tempo, beat phase, downbeats and phrase continuity |
| Harmonic | Compatibility of the sections' tonal content |
| Melodic | Potential melodic interference or clashes |
| Structural | Suitability of entrances, exits and phrase boundaries |
| Energy | Whether intensity changes support the arrangement |
| Vocal role | Whether vocals and instrumentals suit the selected overlay |
| Processing feasibility | Whether required adjustments are likely to preserve audio quality |

The engine produces scores and reasons for ranking candidates. Scores narrow the search; they do not guarantee that a mashup will sound good. Rendered audio remains the final test.

### 3.3 Arrangement Engine

Turns compatible clips into a complete musical sequence. It determines section order, cut points, overlap regions, transition duration, and required tempo or pitch adjustments.

Groove supports three arrangement strategies:

1. **Sequential transitions — primary:** one section leads into another, with the incoming section selected from a suitable point in another track.
2. **Vocal + instrumental overlays:** vocals from one track are layered over instrumental material from another.
3. **Full-audio overlays:** portions of both complete mixes overlap, with vocals and instruments from both tracks present.

These strategies can be combined within one arrangement. For example, a vocal-and-instrumental overlay can lead into a sequential transition.

### 3.4 Rendering Engine

Converts an arrangement into a sequence of audio operations. It extracts source regions, applies alignment and adjustments, joins or layers clips, balances levels, applies transitions, and exports the result.

The output is a playable audio file. Groove can render multiple high-ranking alternatives so users can compare them rather than relying on a compatibility score alone.

## 4. Arrangement Modes

The same engines support three levels of user control:

- **Automatic:** Groove discovers sections, generates and ranks arrangements, and renders alternatives.
- **Manual:** users select sections, cut points, overlaps and adjustments.
- **Hybrid:** Groove proposes an arrangement that users can edit and refine.

Automatic discovery and arrangement generation are central to Groove. Manual editing is a way to guide the result, not a requirement for producing the initial mashup.

## 5. Proposed Technology Stack

| Layer | Technology | Responsibility |
|---|---|---|
| Frontend | React, TypeScript, Vite | Audio workspace, playback, waveform and arrangement timeline |
| Backend | Python, FastAPI | Application API and coordination of analysis and rendering jobs |
| Audio analysis | Librosa | Initial tempo, beat, chroma, energy and feature extraction |
| Additional music analysis | All-In-One; Essentia for evaluation | Downbeat, beat and structure analysis where needed |
| Numerical processing | NumPy, SciPy | Feature calculations and signal-processing operations |
| Audio I/O | SoundFile | Reading and writing audio data |
| Source separation | Demucs (optional) | Vocal and instrumental stem extraction for overlay workflows |
| Audio processing | FFmpeg | Decoding, trimming, mixing, effects, encoding and export |
| Time-stretching and pitch shifting | Rubber Band | Tempo and pitch adjustment while preserving audio quality |
| Background jobs | To be selected | Running longer analysis, separation and rendering tasks |

Librosa is the initial analysis choice. All-In-One and Essentia are complementary candidates to evaluate for specific analysis requirements, not mandatory dependencies. Demucs is optional because stem separation adds processing cost and can introduce artefacts. The final stack depends on measured quality, performance, compatibility and licence suitability.

## 6. Application Architecture

The proposed application uses a web interface with a Python processing backend.

- **Frontend:** imports tracks, displays waveforms and arrangements, provides playback, and lets users edit or compare candidates.
- **Backend API:** manages projects, accepts processing requests, and returns analysis and arrangement data.
- **Audio pipeline:** performs analysis, section discovery, candidate generation, scoring, arrangement and rendering.
- **Job execution:** handles long-running tasks such as full-track analysis, stem separation and rendering.

Browser-side processing may be suitable for lightweight tasks and playback. Heavier analysis and rendering are expected to run through the backend initially. The exact division remains an implementation decision based on performance, memory use, privacy and deployment cost.

## 7. Evaluation

Groove evaluates both the generated arrangement and the rendered audio.

- Transition rhythm and phrase continuity.
- Harmonic and melodic clashes.
- Vocal clarity in overlays.
- Energy progression and arrangement coherence.
- Artefacts from time-stretching, pitch shifting or stem separation.
- Rendering time and amount of manual correction required.

A candidate is not considered successful just because its features match or its compatibility score is high. The rendered mashup must sound coherent when played.

## 8. Technical Scope

The main engineering challenge is the arrangement system: searching across sections and cut points, generating alternatives, ranking them, and turning selected arrangements into convincing audio.

Music-analysis and audio-processing libraries provide building blocks, but they do not make these arrangement decisions for Groove. The candidate-generation, compatibility, arrangement and refinement logic belongs to Groove itself.

Stem separation, advanced effects and more complex overlay strategies extend the system, but the primary workflow remains the discovery and rendering of musically convincing sequential transitions.
