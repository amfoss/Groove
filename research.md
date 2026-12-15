# Groove Research

> **TL;DR:** The research moved Groove from an analysis/DJ-assistant idea towards creating actual mashups from selected sections of existing songs. Existing tools already cover many individual features, so Groove cannot claim novelty from BPM/key analysis, stems, transitions or timelines alone. The area worth exploring is section-level selection, comparison, arrangement and rendering with less manual effort. Librosa is the current choice for initial analysis, while technical results, audience assumptions and legal questions still need validation. Development should use original or appropriately licensed audio.

This document brings together the problem discovery, existing-tool research, audience thinking, audio-library comparison and copyright findings. I kept the main observations and decisions here so the research does not get split across too many files.

## 1. The problem I started with

Creating a mashup is more than putting two songs together. The process can involve:

- Finding songs and sections that could work together.
- Separating vocals and instrumentals where needed.
- Matching tempo, beats and musical phrases.
- Adjusting pitch, volume and other audio properties.
- Planning transitions and arranging the sections.
- Mixing and exporting the final audio.

Someone might hear two songs and imagine how their vocals, drops or instrumentals could work together, but creating that result can take quite a bit of editing experience.

This is why I moved the idea away from only analysing songs or acting as a DJ assistant. The main output needs to be an actual mashup, not just BPM values, compatibility scores or timestamps.

## 2. Existing tools I explored

I started by looking at music-analysis and DJ tools, then expanded the research to products that help create or generate mashups.

| Tool | What I found | What it means for Groove |
|---|---|---|
| [DJ.Studio](https://dj.studio/) | Provides mashup mode, track arrangement, stem-based workflows, transitions and export. | Mashup creation, timelines and export are already established. I want to understand how much of the section selection and arrangement is automated. |
| [Mixed In Key](https://mixedinkey.com/) | Focuses on key detection and harmonic mixing. Its mashup features include partner suggestions and previews. | Key detection and finding possible mashup partners are not new. The interesting question is how useful the section-level decisions can be. |
| [VirtualDJ](https://www.virtualdj.com/) | Includes track analysis, beat synchronisation, automatic mixing, stems, effects and structure-related features. | Many individual DJ and audio-processing features already exist. They are not differentiators on their own. |
| [TuneBat](https://tunebat.com/) | Shows track information such as BPM, key and energy. | Showing song statistics alone is not enough. The difficult part is using the information to find sections that actually sound good together. |
| [Mixmap.AI](https://mixmap.ai/) | Explores mood-based DJ sets, energy curves, recommendations and mix points. | Mood and energy-based music planning already exists. I need to distinguish planning a set from generating a finished mashup. |
| [Fadr](https://fadr.com/) | Provides online music tools including stem separation and remix-related workflows. | Separation and remix tools already exist, so Groove's value cannot rely on simply offering those features. |
| [AutoMashup](https://arxiv.org/abs/2508.06516) | Research project exploring automatic mashup generation using music analysis and source separation. | This is relevant prior work for understanding automatic section selection and mashup generation. |

I also came across other products such as Lacuna.fm, MusicMate, Apple Music AutoMix, TryMusic AI, Beatoven and Suno. They cover different parts of music discovery, mixing or music generation. I am keeping the distinction clear because Groove is meant to rearrange existing recordings, not generate new music.

### What I took from the comparison

- BPM and key analysis, stem separation, transitions, effects and export are already available in existing products.
- A graphical timeline is not a new feature by itself.
- I cannot claim that Groove is unique just because it combines these features.
- The part I am most interested in is finding useful sections from anywhere in the songs, comparing specific section pairings, planning the arrangement and generating the complete mashup with less manual work.
- I have not completed a hands-on benchmark of every product, so some comparisons are based on the product information and documentation I reviewed.

## 3. Who I think Groove could help

Initially, I was mainly thinking about DJs because the idea started as an intelligent DJ assistant. After looking at existing DJ software, I realised that experienced DJs already have powerful tools and established workflows.

So I started thinking more about beginners and content creators.

### Beginners and music enthusiasts

They might have an idea of how two songs should sound together but may not understand harmonic mixing, phrase matching, beat alignment or pitch adjustment. They mainly want to turn the idea into something they can listen to.

### Content creators

Someone making a reel, travel edit or video might want the music to start slowly, build up and end with an energetic section. They may already know the duration and feeling they want, but creating that progression manually can take time.

I also read a [Deloitte Insights article](https://www.deloitte.com/us/en/insights/industry/technology/digital-media-trends-consumption-habits-survey/2024/ugc-videos-music-discovery.html) about music discovery through user-generated videos and the connection between music, emotions and stories. It gave me useful context, but it does not directly prove that content creators need an automatic mashup tool.

### DJs and producers

I am not ruling them out. They could use Groove to quickly explore combinations, preview possible arrangements and experiment before refining a mix manually. For now, I see them as a secondary audience.

I also started looking at users through three dimensions: what they want to do with music, how much they know about music and how strong their musical intuition is. Someone can know what sounds good without knowing the technical terms, so music knowledge and intuition are not necessarily the same thing.

These audience ideas are still assumptions from research. I have not validated them through completed user interviews.

## 4. Audio-library research and my decision

I compared Essentia and Librosa because both provide audio-analysis features that could help Groove understand songs.

### Essentia and Essentia.js

Essentia provides a collection of music and audio-analysis algorithms. Essentia.js makes parts of this functionality available in JavaScript through WebAssembly.

The areas I considered it for include:

- Rhythm and tempo analysis.
- Key and tonal analysis.
- Spectral and other audio descriptors.
- Additional music-analysis features that may become useful later.

I had already worked with Essentia.js and WebAssembly, so I was familiar with the approach. However, that did not automatically make it the best choice for Groove.

The main concern I found was licensing. Essentia's open-source version uses AGPL-3.0, and a separate commercial licensing option is available. This is something I wanted to consider before making it a core dependency, especially if Groove has commercial possibilities later.

### Librosa

Librosa is a Python library for music and audio analysis. The features relevant to the initial Groove pipeline include:

- Tempo estimation and beat tracking.
- Chroma features for pitch-class and harmonic information.
- Onset detection.
- Spectral features and other audio descriptors.

Librosa uses the ISC licence, which is permissive and allows commercial use subject to its conditions. Its dependencies still have their own licences, so those need to be considered separately.

### What I decided

I decided to use **Librosa as the primary library for the initial audio-analysis pipeline**.

The main reasons were:

- Its ISC licence gives us more flexibility for future commercial use.
- It already provides many of the analysis features needed to start building Groove.
- I wanted to avoid making Essentia's AGPL licensing a core dependency at this stage.

I am not ruling Essentia out completely. I am still interested in whether it has specific features that Librosa does not provide or that could improve the analysis later.

This is a decision based on the features and licensing I reviewed. I have not benchmarked both libraries on the same set of tracks, so I am not claiming that Librosa is technically more accurate or faster.

## 5. Copyright and music access

I looked into copyright because Groove processes existing recordings and can create a new audio output from parts of them.

The important distinction is that a musical composition and a sound recording can have separate rights. Using part of a commercial recording can involve rights related to the recording as well as the underlying musical work.

A user uploading a song does not automatically give Groove permission to store, modify, distribute or make the resulting mashup available to others. A private-use checkbox also does not automatically solve those rights questions.

Some points from the research:

- The Indian Copyright Act, 1957 includes rights relating to musical works and sound recordings. Relevant provisions include Section 14 and the provisions on infringement and exceptions in Sections 51 and 52.
- Spotify's developer policy restricts using its content to create mixes, remixes or similar derivative experiences. Its API should not be treated as a source of audio for mashup processing.
- YouTube's API policies and Terms of Service restrict downloading or storing audio/video content outside permitted functionality.
- Having access to song metadata or a short preview does not mean Groove has access to the full audio or permission to process it.
- Local processing may reduce the need to upload recordings, but it does not automatically remove copyright obligations.

For development and shared testing, I am considering original audio, audio explicitly provided for experimentation and tracks whose licences allow the intended modification and use. The licence needs to be checked for modification, redistribution, commercial use and attribution requirements.

Software licensing is separate from music copyright. Each library, dependency and model needs its own licence review. For machine-learning tools, the model weights may have terms that differ from the code licence.

The legal position for a public product depends on the exact workflow and use. This research is not legal advice, and the product's distribution and licensing model still need proper review.

## 6. Current research direction

The research has moved Groove from a general DJ-assistant idea towards a platform that finds and combines useful sections of existing songs and produces an actual mashup.

The main areas I am continuing to explore are:

- How well the analysis tools identify beats, musical features and useful song sections.
- How to compare specific sections rather than relying only on whole-song BPM and key.
- How much of the mashup process existing tools already automate.
- Whether stem separation makes a meaningful difference to the final result.
- How audio can be processed and stored without creating unnecessary copyright, privacy or infrastructure problems.
