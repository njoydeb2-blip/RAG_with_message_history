"# RAG_with_message_history" 
# Project Setup Guide

This README will help you run the project easily on your system.

---

## 🚀 Steps to Run the Project

### **1. Open the Project Folder in VS Code**

* Open **Visual Studio Code**.
* Click **File → Open Folder**.
* Select the folder that contains:

  * `app.py`
  * `requirements.txt`

---

## **2. Open the VS Code Terminal**

* Go to **Terminal → New Terminal**.
* A terminal window will open at the bottom of VS Code.

---

## **3. Create a Python Virtual Environment**

You can use any method you prefer. Here, an **Anaconda virtual environment** is created.

Run the following command in the terminal:

```bash
conda create -n venv python=3.10
```

Then activate the environment:

```bash
conda activate venv
```

> ⚠️ If you prefer not to use Anaconda, you can also use:
>
> ```bash
> python -m venv venv
> source venv/bin/activate  # Mac/Linux
> venv\Scripts\activate    # Windows
> ```

---

## **4. Install Required Libraries**

Make sure your virtual environment is activated.

Install all dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## **5. Run the Streamlit App**

Start the application using:

```bash
streamlit run app.py
```

This will automatically open the app in your default browser.

---

# 🖥️ Application Usage (GUI Guide)

Once the webpage opens:

### **1. Enter Your Cerebras API Key**

* Search on YouTube for “How to create Cerebras API key”.
* It is **free of cost**.
* Paste the key in the input box.

### **2. Enter a Session ID**

* This acts like a name to store and remember chat history.
* Example: `default_session`
* You may change this to any name.

### **3. Upload Your PDF File**

* Click **Upload File** and choose a PDF.
* Embedding may take **3–4 seconds**, so be patient.

### **4. Ask Your Question**

* A question box will appear.
* Type your question.
* Wait **1–2 seconds**.
* The answer will be displayed automatically.

---

## ✅ You're Ready!

Your project should now be running smoothly. Enjoy using your custom PDF question-answering system powered by Cerebras!

If you face issues, check your environment or reinstall the dependencies.
