# Docling OCR - PDF to AI ready text you can work with Converter

A simple tool that converts PDF books and documents into clean, readable text files. Perfect for extracting content from PDFs to use in note-taking apps, ChatGPT, or anywhere else you need plain text.

## What Does This Do?

This tool takes a PDF file (even scanned books with images) and converts it into a Markdown text file that preserves the structure, headings, and paragraphs.

**Example:**
- Input: `MyBook.pdf` (a 400-page book)
- Output: `output.md` (clean, readable text with proper formatting)

You can then copy this text into any app, search through it easily, or feed it to AI tools for analysis.

---

## What You'll Need

Before getting started, here's what you need:

- **A Mac computer** - This guide is written for macOS
- **Python 3.9 or newer** - A programming language that's probably already on your Mac. We'll check this together.
- **Homebrew** - Think of this as an "app store" for developer tools. We'll install it if you don't have it.
- **Terminal app** - A built-in Mac app for typing commands. Don't worry, we'll walk through every step.

---

## Installation Guide

Follow these steps carefully. Each step is explained in detail.

### Step 1: Download This Project from GitHub

**Option A: Download as ZIP (Easiest)**

1. Once this project is on GitHub, click the green **"Code"** button near the top of the page
2. Select **"Download ZIP"**
3. Your Mac will download a file called `docling-ocr-main.zip` to your Downloads folder
4. Double-click the ZIP file to unzip it
5. You'll now have a folder called `docling-ocr-main` in your Downloads

**Option B: Using Git (If You're Comfortable with Terminal)**

Open Terminal and run:
```bash
git clone https://github.com/YOUR-USERNAME/docling-ocr.git
cd docling-ocr
```

### Step 2: Open Terminal

Terminal is where we'll type commands to set everything up.

1. Open **Finder**
2. Go to **Applications** → **Utilities** → **Terminal**
3. Double-click **Terminal** to open it

You'll see a window with some text and a cursor. This is where we'll type commands.

### Step 3: Navigate to the Project Folder

We need to tell Terminal to work inside the project folder you just downloaded.

**Type this command** (press Enter after typing):

```bash
cd ~/Downloads/docling-ocr-main
```

If you moved the folder somewhere else, adjust the path. For example, if it's on your Desktop:

```bash
cd ~/Desktop/docling-ocr-main
```

**Verify you're in the right place** by typing:

```bash
ls
```

You should see files listed, including `ocr_with_docling.py` and `README.md`.

### Step 4: Install Prerequisites

Now we'll install the tools this project needs.

#### 4a. Check if Python is Installed

Type this command:

```bash
python3 --version
```

You should see something like `Python 3.13.3` or similar. If you see a version 3.9 or higher, you're good! If not, download Python from [python.org](https://www.python.org/downloads/).

#### 4b. Install Homebrew (If You Don't Have It)

Homebrew makes it easy to install developer tools. Check if you have it:

```bash
brew --version
```

If you see a version number, skip to step 4c. If you see "command not found", install Homebrew:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Follow the on-screen instructions. This might take a few minutes.

#### 4c. Install Tesseract and Poppler

These tools help read text from scanned PDFs:

```bash
brew install tesseract poppler
```

**What these do:**
- **Tesseract** - Reads text from images (OCR = Optical Character Recognition)
- **Poppler** - Helps process PDF files

This will take a few minutes to download and install.

### Step 5: Set Up the Project

Now we'll set up a "virtual environment" (a separate space for this project's tools) and install the main conversion library.

#### 5a. Create Virtual Environment

Type this:

```bash
python3 -m venv .venv
```

You won't see much output. That's normal. This creates a folder called `.venv` in your project.

#### 5b. Activate the Virtual Environment

Type this:

```bash
source .venv/bin/activate
```

You should now see `(.venv)` at the beginning of your Terminal prompt. This means the virtual environment is active.

**Important:** Every time you open Terminal to use this tool, you'll need to:
1. Navigate to the project folder (`cd ~/Downloads/docling-ocr-main`)
2. Activate the environment (`source .venv/bin/activate`)

#### 5c. Install Docling

Now install the PDF conversion library:

```bash
pip install docling
```

You'll see a lot of text scrolling by as it downloads and installs. This might take 2-5 minutes. When it's done, you'll see your Terminal prompt again.

**Congratulations!** Installation is complete.

---

## How to Extract Content from a PDF Book

Now that everything is installed, here's how to convert a PDF to text.

### Step 1: Prepare Your PDF

1. Find the PDF book or document you want to convert
2. Copy it into the project folder
   - **Easy way:** Open Finder, navigate to your PDF, then drag and drop it into the `docling-ocr-main` folder
   - The PDF should be in the same folder as `ocr_with_docling.py`

### Step 2: Edit the Script

We need to tell the script which PDF file to convert.

1. Open the file `ocr_with_docling.py` in a text editor:
   - **Option 1:** Right-click the file → "Open With" → "TextEdit"
   - **Option 2:** If you have Visual Studio Code or another code editor, use that

2. Find line 3, which looks like this:
   ```python
   source = "ColdStartProblem.pdf"
   ```

3. Change the filename to match your PDF. For example, if your PDF is called `MyBook.pdf`, change it to:
   ```python
   source = "MyBook.pdf"
   ```

4. Save the file (Command + S)

### Step 3: Run the Conversion

Now we'll convert the PDF!

1. Make sure Terminal is still open in your project folder
2. Make sure you see `(.venv)` at the beginning of your prompt (if not, run `source .venv/bin/activate`)
3. Type this command:

```bash
python ocr_with_docling.py
```

**What to expect:**
- The script will start processing your PDF
- For large books (like 300+ pages), this can take several minutes
- You'll see a success message when it's done: `✅ Done! Saved to output.md`

### Step 4: Find Your Converted Text

1. Open Finder and go to your project folder (`docling-ocr-main`)
2. You'll see a new file called `output.md`
3. Open it with TextEdit, VS Code, or any text editor

**What you'll find:**
- All the text from your PDF
- Headings preserved (marked with `#`)
- Paragraphs and structure maintained
- Tables converted to readable format
- Image locations marked with `<!-- image -->` comments

You can now copy this text and use it anywhere you want!

---

## Example Results

This tool has successfully converted:

- **400-page book** ("The Cold Start Problem") → 7,110 lines of clean Markdown
- **Technical PDFs** with complex layouts and code snippets
- **Scanned documents** with images (using OCR)

**What the Markdown output includes:**
- Headings organized by level
- Clean paragraphs without weird spacing
- Tables in readable format
- Markers showing where images were in the original

---

## Converting Additional PDFs

To convert another PDF:

1. Place the new PDF in the project folder
2. Edit `ocr_with_docling.py` and change the `source = "filename.pdf"` line
3. Run `python ocr_with_docling.py` again
4. Your new output will replace the old `output.md` file

**Tip:** If you want to keep multiple outputs, rename `output.md` before converting another file. For example, rename it to `FirstBook.md`.

---

## Troubleshooting

### "command not found" Error

**Problem:** Terminal says it doesn't recognize `python3`, `pip`, or `brew`.

**Solution:**
- Make sure you've installed Python and Homebrew following steps 4a and 4b
- Try closing Terminal and opening a new window
- Check if you need to add tools to your PATH (this is advanced - search online for "add Python to PATH on Mac")

### "File not found" Error

**Problem:** The script says it can't find your PDF.

**Solution:**
- Check the filename spelling in `ocr_with_docling.py` (including the `.pdf` extension)
- Make sure the PDF is in the same folder as the script
- Try using the full path: `source = "/Users/yourname/Downloads/MyBook.pdf"`

### Virtual Environment Not Activating

**Problem:** You don't see `(.venv)` in your Terminal prompt.

**Solution:**
- Make sure you're in the project folder: `cd ~/Downloads/docling-ocr-main`
- Try the activation command again: `source .venv/bin/activate`
- Check that the `.venv` folder exists in your project folder

### Homebrew Installation Issues

**Problem:** Homebrew won't install or shows errors.

**Solution:**
- Visit [brew.sh](https://brew.sh) for the latest installation instructions
- Make sure you have macOS 10.13 or newer
- Check that you have a working internet connection

### Conversion Takes a Long Time

**Problem:** The script has been running for many minutes.

**Solution:**
- This is normal for large PDFs! A 400-page book can take 5-10 minutes
- Watch for error messages - if you see errors, the process may have failed
- If it's been more than 15 minutes for a normal-sized PDF, try pressing Control + C to cancel and run again

---

## What's Next?

Now that you have your text extracted, here are some ideas:

- **Paste into ChatGPT** - Ask questions about the content or get summaries
- **Import into note-taking apps** - Apps like Obsidian, Notion, or Apple Notes can open Markdown files
- **Search the content** - Use Command + F to search for specific topics
- **Create a library** - Convert all your PDF books and build a searchable text library

---

## About This Project

This tool is built using **Docling**, a powerful PDF understanding library created by IBM Research. Docling uses AI to analyze document layouts, recognize text from images, and preserve formatting.

**Built with:**
- [Docling](https://github.com/DS4SD/docling) by IBM Research
- Python 3.13
- EasyOCR and Tesseract for text recognition

**Created by:** [@andrewsuther](https://github.com/andrewsuther)

For advanced users who want to explore more features (progress tracking, JSON export, batch processing), check out the [Docling documentation](https://ds4sd.github.io/docling/).

---

## Rule of Thumb

Rule of thumb: if the document is longer than ~30 pages or you need precise answers, split it into chunks. Large PDFs work best when treated as a searchable library, not a single prompt.

## Learnings

Building this tool clarified a key insight:

- **PDF → Markdown is necessary but not sufficient for AI use at scale.**
- Large documents exceed an AI’s working memory, which leads to vague or incomplete answers if treated as a single block of text.

What works reliably is a staged workflow:

> **convert → chunk + search → ask targeted questions → get grounded answers**

This project currently focuses on the **hardest and most failure-prone step**: converting PDFs (including scanned books) into clean, structured Markdown that downstream tools can reliably use.

---

## Next Steps

The goal is to evolve this from a simple converter into a **practical, AI-ready document workflow**, while keeping things simple and local-first.

Planned improvements include:

### 1. Automatic Chunking
- Split Markdown output by headings and sections
- Generate:
  - a `chunks/` directory (one file per section)
  - an `index.json` file with metadata (chapter, title, order, source pages)

### 2. Basic Local Search
- Lightweight keyword search across chunks
- Enables finding the *right section first* before involving AI
- No vector database required

### 3. AI Usage Guide
- Clear guidance on how to use large documents with AI effectively
- Includes:
  - chapter-specific prompting examples  
  - retrieval-first prompts (“Here’s the relevant section…”)  
  - progressive summarization (section → chapter → book map)

### 4. Optional Advanced Path
- Hooks for users who want to integrate with:
  - embeddings... or Recursive Language Models approach to reinvent this workflow without the constraints of RAG and chunking
  - RAG pipelines
  - note-taking tools like Obsidian or Notion


---

### Project Philosophy

This project aims to stay **simple, transparent, and local-first**.

The focus is not “magic AI,” but on producing **clean inputs and predictable workflows** so AI tools behave consistently and accurately.

---

## Questions or Issues?

If you run into problems or have questions:

1. Double-check that you followed each installation step
2. Review the Troubleshooting section above
3. Search online for the specific error message you're seeing
4. Open an issue on GitHub (once this project is published)

Happy converting! 📚
