# 🤖 25 Beginner AI Projects — AI Sunday Beginner Lab

**25 tiny steps into Artificial Intelligence.** No experience needed: you learn by building.

This portal is a friendly first journey through **Machine Learning (ML), Neural Networks (NN), Deep Learning (DL), Natural Language Processing (NLP) and Large Language Models (LLMs)**. There are five small Python projects in each area, each with complete source code you can run in **Google Colab** or **VS Code**.

| 25 | 5 × 5 | 1 |
|:--:|:--:|:--:|
| Projects | Learning areas | Language (Python) |

## 🌐 Open the portal

The whole portal is a single self-contained `index.html` page. Open it in any browser, or view it online:

👉 **https://srinipusuluri.github.io/ai-ml-llm-projects-basics/**

The portal includes:
- A searchable project library you can filter by area (ML, NN, DL, NLP, LLM)
- The purpose, key concept, dependency and full source code for each project
- A downloadable setup guide and a `.zip` of all source code
- A light/dark theme toggle

## 🧭 Beginner path

1. Start with **ML**
2. Move on to **NN**, then **DL**
3. Finish with **NLP** and **LLMs**

> Project 21 is optional and needs an API key. Projects 22–25 run fully offline.

## 📚 Project list

### 1️⃣ Machine Learning (ML)
| # | Project | Concept | Library |
|---|---|---|---|
| 1 | House Price Prediction | Linear regression | scikit-learn |
| 2 | Iris Flower Classifier | Classification | scikit-learn |
| 3 | Student Score Prediction | Regression | scikit-learn |
| 4 | Customer Groups with K-Means | Unsupervised clustering | scikit-learn |
| 5 | Tiny Spam Detector | Text classification | scikit-learn |

### 2️⃣ Neural Networks (NN)
| # | Project | Concept | Library |
|---|---|---|---|
| 6 | Meet One Neuron | Inputs × weights + bias, then sigmoid | numpy |
| 7 | Perceptron AND Gate | Weights adjust when the prediction is wrong | built-in |
| 8 | Solve XOR with a Neural Network | Forward pass and backpropagation | numpy |
| 9 | Handwritten Digit MLP | A dense network learns from 8×8 digit images | scikit-learn |
| 10 | Activation Function Lab | ReLU, Sigmoid and Tanh shape a neuron's output | numpy |

### 3️⃣ Deep Learning (DL)
| # | Project | Concept | Library |
|---|---|---|---|
| 11 | First CNN: Digit Recognition | Convolution layers learn image patterns | tensorflow |
| 12 | Toy Image Classifier | Synthetic pictures, no download needed | tensorflow |
| 13 | Transfer Learning Demo | Pre-trained models save time (first run downloads weights) | tensorflow |
| 14 | Denoising Autoencoder | Learning to reconstruct the input | tensorflow |
| 15 | Image Augmentation Playground | Flips and rotations create extra training data | tensorflow |

### 4️⃣ Natural Language Processing (NLP)
| # | Project | Concept | Library |
|---|---|---|---|
| 16 | Clean and Tokenize Text | Text preparation, the first NLP step | built-in |
| 17 | Word Frequency Counter | Counting words after removing stop words | built-in |
| 18 | Positive or Negative Sentiment | Learning which words go with each label | scikit-learn |
| 19 | News Topic Classifier | TF-IDF turns words into numeric features | scikit-learn |
| 20 | Find Names, Places and Dates | Introduction to named entity recognition | built-in |

### 5️⃣ Large Language Models (LLM)
| # | Project | Concept | Library |
|---|---|---|---|
| 21 | Your First LLM API Call *(optional)* | Calling an LLM API (needs a private key and may cost money) | openai |
| 22 | Build Your First Chatbot | The message-and-response loop | built-in |
| 23 | Ask Questions About Your Text | TF-IDF similarity, a first step toward RAG | scikit-learn |
| 24 | Simple Text Summarizer | Offline extractive summary by word frequency | built-in |
| 25 | Mini RAG: Ask Your Notes | Retrieval before answer generation, fully offline | scikit-learn |

## ⚙️ Getting started

**Option A: Google Colab (easiest)**
1. Open [colab.research.google.com](https://colab.research.google.com) and create a new notebook.
2. Copy a project's code from the portal into a cell and run it. Colab already includes most of the libraries.

**Option B: VS Code (local)**
```bash
# Python 3.9+ recommended
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install numpy scikit-learn tensorflow
# Only for project 21:
pip install openai
```
Then save a project's code as a `.py` file and run it:
```bash
python 01_house_price.py
```

> 🔐 **Project 21:** keep your API key private. Set it as an environment variable (`OPENAI_API_KEY`) and never commit it to GitHub.

## 🗂️ Repository structure

```
ai-ml-llm-projects-basics/
├── index.html   # The complete portal (projects, code, setup guide, downloads)
├── projects/    # One folder per project, used in the YouTube videos
│   ├── ML/      # 01_house_price ... 05_spam_detector
│   ├── NN/      # 06_one_neuron ... 10_activation_lab
│   ├── DL/      # 11_first_cnn ... 15_image_augmentation
│   ├── NLP/     # 16_clean_tokenize ... 20_simple_ner
│   └── LLM/     # 21_first_llm_api ... 25_mini_rag
└── README.md
```

Each project folder has the code, a `requirements.txt` and a `README.md` with its real output.

## 👨‍🏫 About

Created by **Srini Pusuluri** for the **AI Sunday** class, a hands-on beginner lab for students who want to learn AI by building.

- GitHub: [@srinipusuluri](https://github.com/srinipusuluri)
- LinkedIn: [pusulurisrinivasa](https://www.linkedin.com/in/pusulurisrinivasa)

⭐ If this helped you learn, please star the repo and share it with a friend who's starting out in AI.
