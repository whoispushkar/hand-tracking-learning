# Hand Tracking – Learning Project

This repository contains my learning experiments with hand tracking
using **MediaPipe** and **OpenCV** in Python.

The goal of this project is to understand how hand landmarks work
and how finger counting and gesture logic can be built from scratch.

---

## What this project currently does
- Captures live video using OpenCV
- Detects a single hand using MediaPipe
- Extracts 21 hand landmarks
- Attempts finger counting using landmark relationships

---

## What I learned
- How MediaPipe hand landmarks are structured
- Why naive axis-based finger detection breaks with hand rotation
- The importance of reference points like the wrist
- Debugging real-time computer vision logic

---

## Current limitations
- Finger counting is sensitive to hand orientation
- No smoothing across frames yet
- Designed as a **learning project**, not production-ready

---

## Planned improvements
- Distance-based finger detection
- Gesture recognition (fist, open palm, peace)
- Temporal smoothing to reduce flicker

---

## Tech stack
- Python
- OpenCV
- MediaPipe
