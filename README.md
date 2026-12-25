# Predicting EV Battery Power

A machine-learning project that predicts EV battery power in kW from BMW i3 real-driving, battery, and heating-system signals. The project includes a trained Random Forest model, a FastAPI prediction API, a Streamlit interface, and a notebook for exploration and model comparison.

## Team

- Moustafa Mahmoud — 240102542
- Youssef Hisham — 240102269

## Dataset

**Battery and Heating Data in Real Driving Cycles (BMW i3)** — [IEEE DataPort](https://ieee-dataport.org/open-access/battery-and-heating-data-real-driving-cycles)

The supplied raw dataset contains 371,786 rows and 51 columns. The notebook derives the target as:

    Battery Power [kW] = Battery Voltage [V] × Battery Current [A] / 1000

The processed model split reported by the project contains 298,478 training rows and 73,308 test rows.

## Project structure

    README.md
    requirements.txt
    app/
      start.bat
      backend/
        main.py
        schemas.py
      frontend/
        app.py
    model/
      battery_power_model.pkl
    notebooks/
      combined_raw_trips.csv
      model.ipynb

## Requirements

- Python 3.10 or newer
- pip

Install the app and notebook dependencies from the project root:

    python -m pip install -r requirements.txt

If you prefer an isolated environment, create and activate one first:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

## Run the application

From the project root, start both services with the batch file:

    .\app\start.bat

The script opens separate backend and frontend windows. Keep both open while using the site.

The frontend is available at:

- Website: http://localhost:8501
- API documentation: http://127.0.0.1:8000/docs

### Start services manually

Use two PowerShell windows from the project root.

Backend:

    Set-Location .\app\backend
    python -m uvicorn main:app --reload

Frontend:

    Set-Location .\app\frontend
    python -m streamlit run app.py

### API endpoints

- GET /health — reports whether the model bundle loaded.
- GET /info — returns the model type and feature names.
- POST /predict — validates an input sample and returns battery_power_kw and tree_spread_kw.

The Streamlit page displays the predicted battery power. Secondary input fields are grouped under **Advanced inputs**.

## Model and reported results

The backend loads model/battery_power_model.pkl relative to the project root. The saved bundle contains the Random Forest model, median imputer, and expected feature names.

The notebook compares Linear Regression, Ridge, Lasso, KNN, Decision Tree, Random Forest, and XGBoost. The supplied Random Forest test results are:

- MAE: 0.6402 kW
- RMSE: 1.3466 kW
- R²: 0.9895
- Custom score labelled Accuracy: 92.59%

The project’s Accuracy is calculated as 100 × (1 − MAE / mean(abs(y_true))); it is not standard classification accuracy. Recall is not defined for this continuous regression target.

## Explore the notebook

The notebook and CSV are both in notebooks/. Start Jupyter from that folder so the notebook can find the CSV using its relative path:

    Set-Location .\notebooks
    jupyter lab

Notebook dependencies are included in requirements.txt.

## Troubleshooting

- **Model file not found:** Confirm model\battery_power_model.pkl exists at the project root.
- **The site cannot reach the API:** Keep the backend window open and check that it reports successful model loading on port 8000.
- **Port already in use:** Stop the existing server with Ctrl+C or close its terminal window before restarting.
- **Notebook cannot find the CSV:** Launch Jupyter from the notebooks folder, or update the notebook’s CSV path to notebooks/combined_raw_trips.csv.
