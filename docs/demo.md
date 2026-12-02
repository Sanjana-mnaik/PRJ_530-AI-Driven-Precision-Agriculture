# Review-2 Demonstration Guide — KrishiAI

## Step-by-Step Student Presentation Script

### Step 1: Launch the Application
Open VS Code in `c:\PRJ-530` and double-click `start_project.bat` (or run `./start_project.bat` in terminal).
Point out that setup automatically verifies Python, sets up `.venv`, installs dependencies, initializes SQLite, checks PyTorch model weights, and starts the server.

### Step 2: Open Web Interface
Open a browser and navigate to `http://127.0.0.1:5000`.
Demonstrate the Home page, highlighting the architecture overview and system capabilities.

### Step 3: Run API Health Check
Click on "API Health" link or navigate to `http://127.0.0.1:5000/health`.
Show the evaluator that status is `"OK"`, database is healthy, and PyTorch model weights are loaded.

### Step 4: Perform Crop Analysis Workflow
1. Click **Crop Analysis** in navigation bar.
2. Select or drag-and-drop a crop leaf image (JPG/PNG/WEBP).
3. Select Field Inputs:
   - Crop Type: **Tomato**
   - Growth Stage: **Flowering Stage**
   - Soil: **Loam Soil**
   - Ambient Temp: **28.5 °C**
   - Rainfall: **140 mm**
   - Irrigation: **Drip Irrigation**
   - Fertilizer: **Balanced NPK**
4. Click **Run Precision Analysis**.

### Step 5: Review Results Screen (`/results/<id>`)
Show the generated results page:
1. **Analyzed Crop Image**: Image preview and metadata.
2. **PyTorch AI Diagnosis**: Highlight the classification output (e.g. `Tomato - Early blight` or `Healthy`), the model confidence score (e.g. `95.5%`), and top-3 probability bars.
3. **Yield Impact Risk**: Point out the defensible potential yield loss % and risk category.
4. **Decision Support**: Review immediate action steps, cultural practices, and nutrient advice.

### Step 6: Verify Database Persistence & Dashboard History (`/history`)
1. Click **History / Dashboard** in navigation bar.
2. Show the newly created record stored in SQLite with timestamp, crop type, AI classification, confidence score, and yield loss %.
3. Click **View Details** to reload the complete stored analysis record.

### Step 7: Demonstrate Automated Test Suite
Open terminal and execute:
```powershell
.\.venv\Scripts\python.exe -m pytest tests/ -v
```
Show the evaluator that 100% of the 16 unit, AI, database, API, and E2E integration tests pass cleanly.
