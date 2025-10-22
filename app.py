from flask import Flask, render_template, send_file, jsonify
from sensors.simulate_data import get_sensor_data
import csv
import os

app = Flask(__name__)

# store readings for report
readings = []

# --- NEW FUNCTION: Water Quality Analysis ---
def analyze_quality(data):
    """Determines the water quality status and alerts based on sensor data."""
    
    # Define typical safe ranges for drinking water (simplified)
    # Source: Based on general water quality guidelines
    MIN_PH = 6.5
    MAX_PH = 8.5
    MAX_TURBIDITY = 5.0 # NTU
    MAX_CONDUCTIVITY = 1000 # µS/cm (Often much higher, but using a tighter range for demo)
    
    alerts = []
    
    # Check pH
    if data["ph"] < MIN_PH or data["ph"] > MAX_PH:
        alerts.append(f"pH ({data['ph']}) is outside the safe range ({MIN_PH}-{MAX_PH}).")
        
    # Check Turbidity
    if data["turbidity"] > MAX_TURBIDITY:
        alerts.append(f"Turbidity ({data['turbidity']} NTU) is too high (max {MAX_TURBIDITY}).")
        
    # Check Conductivity (TDS proxy)
    if data["conductivity"] > MAX_CONDUCTIVITY:
        alerts.append(f"Conductivity ({data['conductivity']} µS/cm) is high (max {MAX_CONDUCTIVITY}).")
    
    # Determine overall status
    if alerts:
        status = "Poor"
    else:
        status = "Good"
        
    data["status"] = status
    data["alerts"] = alerts
    
    return data
# ----------------------------------------------


# 1. Dashboard route: Just renders the HTML template.
@app.route('/')
def dashboard():
    return render_template("dashboard.html")

# 2. Data API route: Returns JSON data for the AJAX call from dashboard.html.
@app.route('/data')
def get_sensor_data_json():
    data = get_sensor_data()        # get simulated sensor values
    
    # --- FIX: Analyze the data and add 'status' and 'alerts' keys ---
    analyzed_data = analyze_quality(data)
    
    readings.append(analyzed_data)  # Store the full data (including status/alerts) for the report
    return jsonify(analyzed_data)   # Return the full data as JSON

# 3. Download Report route: Writes the collected data to a CSV and sends it.
@app.route('/download')
def download_report():
    filename = "uploads/water_report.csv"
    os.makedirs("uploads", exist_ok=True)

    # --- UPDATED FIX: Include 'status' and 'alerts' in the report file ---
    writer_fieldnames = ["ph", "conductivity", "turbidity", "temperature", "status", "alerts"]

    # Write readings into a CSV file
    with open(filename, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=writer_fieldnames)
        
        # Write user-friendly headers for the file
        writer.writerow({
            "ph": "pH",
            "conductivity": "Conductivity (µS/cm)",
            "turbidity": "Turbidity (NTU)",
            "temperature": "Temperature (°C)",
            "status": "Quality Status",
            "alerts": "Alerts"
        })
        
        # Write the actual sensor data
        for row in readings:
            # The 'readings' now contains 'status' and 'alerts' thanks to the /data route update
            writer.writerow(row)

    return send_file(filename, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)