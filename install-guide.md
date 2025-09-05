A clean and well-structured `.md` file that can be used as a guide or include in your project folder. It walks through creating a virtual environment and installing the packages needed for example; NLP assignments using `nltk`, `spacy`, and `gensim`.

---

```markdown
# 🧪 Setting Up Python Virtual Environment for NLP Projects

This guide walks you through creating a virtual environment and installing essential NLP packages for your applied learning assignments.

---

## ✅ Step 1: Create a Virtual Environment

Navigate to your project folder in the terminal:

```bash
cd C:\Users\abbby\Desktop\I_Program\schools\python\machine-learning\nlp
```

Create a virtual environment named `venv`:

```bash
python -m venv venv
```

---

## ✅ Step 2: Activate the Virtual Environment

### 🔹 On Windows:

```bash
.\venv\Scripts\activate
```
You should see your terminal prompt change to something like:

```
(venv) C:\Users\abbby\Desktop\I_Program\schools\python\machine-learning\nlp>
```

### 🔹 On macOS/Linux:

```bash
source venv/bin/activate
```

---

## ✅ Step 3: Install Required Packages

Install the core NLP libraries:

```bash
pip install nltk spacy gensim
```

---

## ✅ Step 4: Download NLTK Resources

In your Python script or notebook, run:

```python
import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('stopwords')
```

---

## ✅ Step 5: Download spaCy Language Model

After installing `spacy`, download the English model:

```bash
python -m spacy download en_core_web_sm
```

Then load it in your code:

```python
import spacy
nlp = spacy.load("en_core_web_sm")
```

---

## ✅ Step 6: Deactivate the Environment (When Done)

To exit the virtual environment:

```bash
deactivate
```

---

## 🧠 Notes

- Keep your `venv` folder inside your project directory for clean organization.
- Add `venv/` to your `.gitignore` file if you're using Git.
- You can create a `requirements.txt` file later to share your environment setup.

