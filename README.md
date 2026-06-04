# Optical Fiber Communication Network Analysis using OTDR, BER, and Fusion Splicing

## Overview

This project presents a comprehensive analysis of optical fiber communication systems through practical laboratory experiments conducted at Hochschule Wismar, Germany. The study focuses on evaluating optical fiber transmission performance using Fusion Splicing, Optical Time Domain Reflectometry (OTDR), and Bit Error Rate (BER) measurements.

The experiments investigate fiber attenuation, splice losses, transmission quality, signal degradation, fault detection, and network diagnostics in both single-mode and multimode optical fibers. Python was used to process experimental data and visualize performance metrics.

---

## Project Objectives

- Understand the structure and characteristics of optical fibers.
- Analyze intrinsic and extrinsic fiber losses.
- Evaluate the quality of fusion-spliced fiber connections.
- Measure optical attenuation in communication links.
- Investigate the relationship between attenuation and Bit Error Rate (BER).
- Analyze OTDR traces to detect faults and transmission losses.
- Visualize experimental results using Python.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Optical Communication Systems
- Fusion Splicing
- OTDR Testing
- BER Analysis

---

## Experimental Modules

### 1. Fusion Splicing Analysis

Fusion splicing is one of the most important techniques used in optical communication networks to permanently join two optical fibers with minimal signal loss.

#### Topics Covered

- Optical fiber structure
- Single-mode and multimode fibers
- Fiber attenuation mechanisms
- Mechanical vs fusion splicing
- Splice alignment techniques
- Fiber handling procedures
- Micro-bending and macro-bending losses

#### Key Findings

- Proper cleaning and cleaving significantly reduce splice losses.
- Fusion splicing provides lower insertion loss compared to mechanical splicing.
- Fiber bending introduces additional attenuation.
- Accurate fiber alignment is critical for maintaining signal quality.

---

### 2. Bit Error Rate (BER) Analysis

The BER experiment evaluates communication reliability by measuring the number of incorrectly received bits under varying attenuation levels.

#### Parameters Measured

- Transmitter output power
- Receiver sensitivity
- Optical attenuation
- Bit Error Rate (BER)
- Eye diagram quality

#### Sample Results

| Attenuation (dB) | BER |
|------------------|------|
| 21.75 | 9.699E-09 |
| 22.75 | 1.447E-06 |
| 23.75 | 7.595E-05 |
| 24.95 | 2.434E-03 |

#### Key Findings

- BER increases rapidly as attenuation increases.
- Signal quality deteriorates with reduced received optical power.
- Receiver sensitivity was approximately -27 dBm.
- The communication system budget was approximately 19 dB.

---

### 3. OTDR (Optical Time Domain Reflectometer) Analysis

OTDR is widely used for fiber network diagnostics and fault localization.

#### Topics Covered

- Fiber characterization
- Fresnel reflections
- Rayleigh scattering
- Event detection
- Dynamic range
- Dead zones
- Fiber length measurement

#### OTDR Observations

- Fiber splice events were detected at approximately:
  - 25 meters
  - 48 meters

- Fresnel reflections were observed at connector interfaces.

- OTDR traces successfully identified:
  - Fiber cuts
  - Connector losses
  - Reflection events
  - Ghost reflections

#### Key Findings

- OTDR enables accurate fault localization.
- Averaging improves signal-to-noise ratio and event visibility.
- Pulse width significantly affects measurement resolution and dead zones.

---

## Data Analysis

Python was used to analyze and visualize experimental measurements.

### Libraries Used

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
```

### Analysis Performed

- BER vs Attenuation visualization
- Optical power analysis
- OTDR trace interpretation
- Fiber attenuation comparison
- Signal quality evaluation

---

## Project Structure

```
optical-fiber-network-analysis/
│
├── data/
│   ├── ber_measurements.csv
│   ├── attenuation_data.csv
│   └── otdr_results.csv
│
├── notebooks/
│   └── optical_analysis.ipynb
│
├── src/
│   ├── ber_analysis.py
│   ├── attenuation_analysis.py
│   ├── otdr_analysis.py
│   └── visualization.py
│
├── reports/
│   ├── Fusion_Splicing_Report.pdf
│   ├── BER_Lab_Report.pdf
│   └── OTDR_Lab_Report.pdf
│
├── figures/
│   ├── ber_vs_attenuation.png
│   ├── attenuation_comparison.png
│   └── otdr_trace.png
│
├── requirements.txt
└── README.md
```

---

## Results Summary

### Fusion Splicing

- Low-loss optical fiber connections achieved.
- Alignment quality strongly impacts splice performance.
- Fiber protection is essential after splicing.

### BER Analysis

- BER increases exponentially with attenuation.
- Receiver sensitivity measured at approximately -27 dBm.
- System transmission budget estimated at 19 dB.

### OTDR Analysis

- Successful identification of splices and reflection events.
- Accurate fiber length and attenuation measurements obtained.
- Effective fault localization using OTDR traces.

---

## Skills Demonstrated

- Optical Communication Systems
- Fiber Optic Network Testing
- Telecommunications Engineering
- Signal Analysis
- Experimental Measurements
- Python Programming
- Data Analysis
- Scientific Visualization
- Technical Documentation

---

## Applications

This project demonstrates practical skills used in:

- Optical Communication Networks
- Telecommunications Engineering
- Network Diagnostics
- Fiber Optic Infrastructure Testing
- Research and Development
- Signal Processing

---

## Future Improvements

- Automated OTDR event detection using Machine Learning.
- Predictive BER modeling.
- Real-time optical network monitoring dashboard.
- Fiber fault classification using AI techniques.

---

## Author

**Srinivasa Prasad Tharun Kumar Chandrayudula Ramachandra**

M.Sc. Information and Electrical Engineering  
Germany

### Connect With Me

- LinkedIn: www.linkedin.com/in/srinivasa-prasad-tharun-kumar-chandrayudula-ramachandra
- GitHub: https://github.com/yourusername

---

## License

This project is intended for educational and research purposes.
