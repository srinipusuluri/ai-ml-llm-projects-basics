# Project 14 of 25: Denoising Autoencoder

Part of **25 Beginner AI Projects** (AI Sunday Beginner Lab) and the YouTube series on **AI & Quantum Simplified**.
Area: **Deep Learning** · Concept: **Rebuilding the input**

Can a network learn to clean static off a picture?

## How it works

An autoencoder squeezes each picture into thirty two numbers and rebuilds it. Trained with noisy pictures in and clean pictures out, it learns to keep the shape and drop the noise.

## Run it

```bash
pip install -r requirements.txt
python 14_denoising_autoencoder.py
```

Or paste the file into a Google Colab cell and press Run.

## Output

```text
Error before cleaning: 0.0248
Error after cleaning:  0.013
Rebuilt image shape: (1, 8, 8, 1)
```

## One thing to remember

The network only learned this kind of noise on these digits. A new kind of mess needs new training.

## Your challenge

Double the noise level and see how much the cleaning still helps.
