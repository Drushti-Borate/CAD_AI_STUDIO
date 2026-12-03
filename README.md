<div align="center">

# CAD AI Studio

**An AI-powered 3D CAD model generator that converts natural language prompts into parametric 3D CAD models using Google Gemini and FreeCAD.**

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI-4285F4?style=for-the-badge&logo=google&logoColor=white)
![FreeCAD](https://img.shields.io/badge/FreeCAD-Headless%20CAD-CB3837?style=for-the-badge)

</div>

---

## What is CAD AI Studio?

**CAD AI Studio** lets you describe a 3D mechanical part or object in plain English (for example, *"Create a 50mm cube with a 20mm cylindrical hole in the center"*) and automatically generates a real, editable 3D CAD model.

Instead of manually writing FreeCAD Python scripts or modeling from scratch, the AI writes, executes, validates, and refines the CAD script for you—then gives you an interactive 3D preview, validation report, and downloadable industry-standard CAD files.

---

## Key Features

- **Natural Language to 3D CAD**: Describe parts in plain English and generate parametric FreeCAD Python scripts via Google Gemini (`google-genai`).
- **Headless CAD Execution**: Builds real 3D geometry using `FreeCADcmd`.
- **Self-Healing Error Refinement**: If FreeCAD encounters a syntax or geometry error, `error_refiner.py` automatically feeds the trace back to Gemini to fix and re-run the script.
- **Interactive 3D Preview & Validation**: Inspect the generated model directly in the browser along with execution logs and a detailed validation summary.
- **Multi-Format Export**: Download models in `.FCStd` (FreeCAD native), `.STL` (3D printing/mesh), and `.BREP` (OpenCASCADE boundary representation).

---

## Screenshots & Walkthrough

### 1. Dashboard
The main workspace where you enter natural language prompts to describe the 3D part you want to generate and manage your CAD generation workflow.

![Dashboard](images/5.1%20Dashboard.png)

### 2. Generated Model 3D Preview
Once the script executes successfully, the generated 3D model is rendered in an interactive preview so you can inspect the geometry right in the browser.

![Generated Model 3D Preview](images/5.2%20Generated%20model%203d%20preview.png)

### 3. Validation Report, Download Buttons & Logs
Access the model's validation status, view execution logs for transparency, and download the exported CAD files (`.FCStd`, `.STL`, `.BREP`).

![Validation Report, Model Download Button and Logs](images/5.3%20Validation%20report,%20model%20downaload%20button%20and%20logs.png)

### 4. Generated Validation Report
Detailed validation output verifying the generated CAD geometry and build checks.

![Generated Validation Report](images/5.4%20generated%20validation%20report.png)

### 5. Generated Cube 3D Model in FreeCAD
The exported `.FCStd` file opened directly in FreeCAD, showing a real, editable parametric 3D model.

![Generated Cube 3D Model in FreeCAD](images/5.5%20generated%20CUBE%203D%20model%20in%20free%20cad.PNG)

### 6. Validation Summary Page
A clean summary view of the validation results for quick verification of model quality and generation status.

![Validation Summary Page](images/5.6%20Validation%20Summary%20page.png)

---

## How It Works

1. **Prompt Input (Frontend)**: You enter a natural language description of the 3D part in the React web interface.
2. **AI Script Generation (Backend + Gemini)**: The FastAPI backend combines your prompt with specialized CAD prompt templates and sends it to the Google Gemini API (`google-genai`) to generate a FreeCAD Python script.
3. **Headless CAD Execution (FreeCAD)**: The backend runs the generated script using `FreeCADcmd` (FreeCAD's headless CLI) to build the 3D geometry.
4. **Automatic Error Refinement**: If FreeCAD encounters a syntax or geometry error during execution, `error_refiner.py` sends the error trace back to Gemini to automatically fix and re-run the script.
5. **Export & Download**: Once built successfully, the model is exported into `.FCStd`, `.STL`, and `.BREP` formats for download.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python, FastAPI, Uvicorn, Pydantic, Google Gemini API (`google-genai`), FreeCAD (`FreeCADcmd`) |
| **Frontend** | React 19, Vite |

---

## Project Structure

```text
cad-ai-studio/
├── backend/
│   ├── main.py                # FastAPI application entry point
│   ├── gemini_service.py      # Google Gemini API integration
│   ├── freecad_executor.py    # Executes generated scripts via FreeCADcmd
│   ├── error_refiner.py       # Self-healing error refinement loop
│   ├── prompt_templates.py    # Structured prompts for CAD script generation
│   ├── routes/                # API route handlers
│   └── requirements.txt       # Python dependencies
├── frontend/
│   ├── src/                   # React components and UI logic
│   ├── package.json           # Node.js dependencies and scripts
│   └── vite.config.js         # Vite configuration
├── images/                    # Project screenshots for documentation
├── .env.example               # Environment variable template
├── .gitignore                 # Git ignore rules
└── README.md                  # Project documentation
```

---

## Prerequisites

Make sure you have the following installed before running the project:

- **Python 3.9+**
- **Node.js 18+** and **npm**
- **FreeCAD** (with `FreeCADcmd` available in your system `PATH`)
- **Google Gemini API Key** (from [Google AI Studio](https://aistudio.google.com/))

---

## Setup & Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd cad-ai-studio
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` in the project root and add your Gemini API key:

```bash
cp .env.example .env
```

Edit `.env`:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
```

### 3. Backend Setup

Navigate to the `backend` directory, create a virtual environment, install dependencies, and start the FastAPI server:

```bash
cd backend
python -m venv venv

# Activate virtual environment:
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate

pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```

The backend API will be running at `http://localhost:8000`.

### 4. Frontend Setup

Open a new terminal, navigate to the `frontend` directory, install dependencies, and start the Vite development server:

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at the local URL shown in your terminal (typically `http://localhost:5173`).

---

## How to Use

1. Start both the **backend** (`uvicorn`) and **frontend** (`npm run dev`) servers.
2. Open the frontend URL in your browser.
3. Type a natural language prompt describing the 3D part you want to create (e.g., *"Create a mounting bracket with 4 corner holes"*).
4. Submit the prompt and wait for Gemini + FreeCAD to generate and validate the 3D model.
5. Inspect the 3D preview and validation report, then download the generated `.FCStd`, `.STL`, or `.BREP` files.

---

## Author

**Drushti Borate**
