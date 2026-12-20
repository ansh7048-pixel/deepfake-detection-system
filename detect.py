"""Academic practice project: deepfake frame-score aggregation starter.
Full version: OpenCV face crops + CNN per frame. Research only.
"""

def aggregate(frame_fake_scores):
    if not frame_fake_scores:
        return {"label": "unknown", "fake_probability": 0.0}
    mean_score = sum(frame_fake_scores) / len(frame_fake_scores)
    # Temporal flicker: large jumps between frames are suspicious.
    jumps = [abs(frame_fake_scores[i] - frame_fake_scores[i-1]) for i in range(1, len(frame_fake_scores))]
    flicker = sum(jumps) / len(jumps) if jumps else 0.0
    combined = min(1.0, 0.8 * mean_score + 0.2 * flicker)
    return {"label": "likely_fake" if combined >= 0.5 else "likely_real", "fake_probability": round(combined, 3)}

if __name__ == "__main__":
    print(aggregate([0.1, 0.12, 0.09, 0.11]))
    print(aggregate([0.82, 0.45, 0.9, 0.6, 0.88]))
