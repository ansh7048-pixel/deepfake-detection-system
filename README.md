# Deepfake Detection System - Academic / Practice Project

> Complex trending-topic practice project for learning media forensics. Research/education only; detection is probabilistic and must not be the sole basis for accusations.

## Overview
A system that analyses video frames and faces to estimate whether media is real or AI-manipulated, combining CNN spatial features with temporal consistency checks.

## Problem
Deepfakes enable fraud, impersonation and misinformation. Automated detection helps platforms and users verify media before trusting or sharing it.

## Features
- Video frame extraction and face detection/cropping
- CNN classifier for real vs fake face frames
- Temporal analysis across frames (flicker, blending artefacts)
- Per-frame and aggregated video-level confidence score
- Explainability concept with Grad-CAM heatmaps
- Evaluation on public datasets with AUC and accuracy

## Tech stack
Python, OpenCV, TensorFlow/PyTorch concepts, EfficientNet/Xception concepts, FastAPI

## Architecture
Video upload -> frame sampling -> face crop -> CNN per frame -> temporal aggregation -> real/fake score with heatmap. detect.py sketches frame scoring and aggregation.

## Setup
1. Clone the repository.
2. Run starter aggregation logic: python detect.py
3. For the full version: pip install opencv-python tensorflow, prepare a labelled dataset such as FaceForensics++ (with permission) and train the CNN.

## Future scope
- Audio-visual inconsistency detection
- Robustness to compression and adversarial attacks
- Browser extension / API for media verification
