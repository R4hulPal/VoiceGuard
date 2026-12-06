# VoiceGuard project notes

## Aim
Create a local prototype that predicts whether an uploaded speech recording belongs to a genuine or synthetic/spoofed class.

## Workflow
1. Collect labelled recordings in `dataset/real` and `dataset/fake`.
2. Decode audio as mono at 16 kHz.
3. Extract MFCC mean/std and spectral centroid, bandwidth, rolloff and zero-crossing features.
4. Train a scikit-learn Random Forest baseline.
5. Evaluate on held-out audio.
6. Serve prediction through FastAPI; display it in React; store history in SQLite.

## Evaluation
Report dataset source, clips per class, speaker/source separation, train/test split, accuracy, precision, recall, F1 and confusion matrix. A random split may overestimate results if clips from the same speaker or source appear in both sets.

## Limitations
The baseline is not a state-of-the-art deepfake detector. It may fail on unseen voices, codecs, languages and cloning systems. A model confidence score is not a calibrated probability unless calibration is evaluated. Never use this result alone for legal, financial or identity decisions. Obtain consent before using voice recordings.

## Viva
React = frontend; FastAPI = API server; Librosa = audio processing; scikit-learn = classifier; SQLite = history; Joblib = model persistence.
