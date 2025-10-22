💧 IoT-Based Water Quality Monitoring and Reporting System (SDG 6)

OverviewThis project is a software simulation of an IoT-based system designed to monitor and report key water quality parameters. Its primary goal is to provide a functional prototype for continuous surveillance and data-driven decision-making, directly supporting United Nations Sustainable Development Goal 6 (Clean Water and Sanitation) by promoting efficient water quality management.The system features a real-time web dashboard (using Flask) that displays simulated sensor readings and provides an immediate quality status check.

✨ FeaturesSimulated Sensor Readings: Generates random, yet realistic, data for pH, Temperature, Turbidity, and Conductivity.Real-Time Quality Check: Data is validated against simplified water quality standards upon retrieval, providing an immediate 'Good' or 'Poor' status with visual color-coding.Dynamic Dashboard: A single-page dashboard (HTML/CSS/JS) updates dynamically via AJAX to display the latest readings instantly.Aesthetic UI: Uses modern CSS for a clean, accessible, and color-coded user interface.Data Reporting: Allows users to download a comprehensive CSV report of all collected readings for long-term analysis.

🚀 Getting StartedThese instructions will get a copy of the project running on your local machine.PrerequisitesYou need Python 3.x installed on your system.InstallationClone the repository:Bashgit clone https://github.com/your-username/iot-water-dashboard.git
cd iot-water-dashboard

Create a Virtual Environment (Recommended):Bashpython -m venv venv
# On Windows:

.\venv\Scripts\activate
# On macOS/Linux:

source venv/bin/activate
Install Dependencies:Install Flask and other required libraries using the requirements.txt file:Bashpip install -r requirements.txt

Running the ApplicationEnsure you are in the root directory (iot-water-dashboard/).Run the Flask application:Bashpython app.py
Access the Dashboard: Open your web browser and navigate to the address shown in your terminal (usually http://127.0.0.1:5000).📁 Project StructureThe project is structured to ensure clear separation of concerns, making the Flask imports and static file serving correct:iot-water-dashboard/

├── app.py                  # Main Flask application, routing, and quality check logic.
├── requirements.txt        # Project dependencies (Flask).
├── dashboard.html          # HTML template for the web dashboard.
|
├── static/
│   └── style.css           # Aesthetic styling for the dashboard.
|
└── sensors/
    ├── simulate_data.py    # Generates the random sensor data.
    └── __init__.py         # Empty file required for Python to recognize 'sensors' as a package.


⚙️ Logic and ConfigurationWater Quality StandardsThe quality check logic in app.py uses these simplified thresholds for demonstration purposes:ParameterQuality Status: GOODQuality Status: POOR (Alert)pH$6.5 \le pH \le 8.5$Outside this rangeTurbidity$\le 5.0$ NTU$> 5.0$ NTU (Cloudy)Temperature$\le 30.0^\circ C$$> 30.0^\circ C$ (Too warm)Conductivity$\le 450 \mu S/cm$$> 450 \mu S/cm$ (High minerals)