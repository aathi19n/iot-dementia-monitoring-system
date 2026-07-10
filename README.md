# IoT-Based Dementia Monitoring System

This project is an IoT-inspired dementia monitoring system that focuses on tracking patient eating behaviour and nutritional intake using sensor-like data and simple analytics. It simulates how smart health systems can observe a patient’s daily routines and support progress evaluation over time. [file:1][file:2]

---

## Features

- Simulates recognition of food items and portion sizes on a plate. [file:2]  
- Estimates how much food is consumed vs. left. [file:2]  
- Calculates total protein intake based on consumed food. [file:2]  
- Analyses hand movement events to detect whether eating activity is happening. [file:2]  
- Demonstrates how such data can contribute to continuous monitoring of dementia patients’ routines and health patterns. [file:1][file:2]

---

## Tech Stack

- **Language:** Python  
- **Libraries:**  
  - `random` – to simulate sensor variations and food quantities [file:2]  
  - `numpy` – numerical handling (can be extended for more analysis) [file:2]  

This code can be extended to integrate with actual IoT sensors, camera-based image processing modules, and cloud backends for real-time monitoring. [file:1]

---

## Project Structure

- `dempatient.py` – main script for simulating food behaviour monitoring, protein calculation, and hand movement analysis. [file:2]  

(If you keep your report locally and not in the repo, mention it here only conceptually if needed.)

---

## How It Works

At a high level:

1. **Food item recognition**  
   The system simulates recognition of food items (e.g., chicken, rice, beans) and assigns random initial quantities for each item to mimic a patient’s meal. [file:2]

2. **Food consumption estimation**  
   A random consumption percentage is generated to estimate how much of each item has been eaten and how much remains. [file:2]

3. **Protein intake calculation**  
   Using an internal database of protein values per 100g (for each food type), the script computes the total protein consumed and per-item protein contribution. [file:2]

4. **Hand movement analysis**  
   Simulated hand movement sensor data is analysed to detect whether eating activity is occurring (e.g., based on the number of movement events). [file:2]

Together, these steps illustrate how IoT and sensor-based monitoring can support understanding of patients’ dietary patterns and overall health status, especially in dementia care scenarios. [file:1][file:2]

---

## Getting Started

### Prerequisites

- Python 3.x installed
- Recommended: create and activate a virtual environment

Install dependencies:

```bash
pip install numpy
```

### Running the script

```bash
python dempatient.py
```

The script will:

- Print recognized food items and their quantities.  
- Show estimated food consumed and remaining percentages.  
- Output protein intake per food item and total protein.  
- Display hand movement analysis and indicate if eating activity is detected. [file:2]

---

## Future Improvements

This project can be extended in several directions:

- Integrate with real IoT sensors or camera modules for actual data instead of random simulation. [file:1]  
- Use computer vision to recognise food items and plate coverage. [file:1]  
- Store readings in a database and visualise trends over time for each patient. [file:1]  
- Add alerting logic when unusual eating patterns are detected (e.g., sudden drop in intake). [file:1]

---

## Author

Developed as an academic project on IoT-based dementia patient monitoring and behaviour analysis.
