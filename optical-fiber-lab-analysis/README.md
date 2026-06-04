# Optical Fiber Communication Lab Analysis

A GitHub-ready project based on three optical communication lab experiments:

- **Fusion splicing and fiber-loss measurement**
- **Bit Error Rate (BER) measurement vs attenuation**
- **OTDR fiber-link analysis and event interpretation**

The project converts laboratory report data into reusable datasets, Python analysis scripts, plots, and a concise technical summary suitable for a GitHub portfolio.

## Project Goals

- Analyze optical fiber attenuation at different wavelengths and modulation frequencies.
- Study how BER changes with attenuation and received optical power.
- Summarize OTDR observations such as dead zones, Fresnel reflections, splice events, ghost reflections, and fiber breaks.
- Present results in a clean, reproducible format using Python.

## Repository Structure

```text
optical-fiber-lab-analysis/
├── data/
│   ├── ber_measurements.csv
│   ├── splicing_loss_measurements.csv
│   └── otdr_events.csv
├── docs/
│   ├── BER_Group1_timeslot-2.pdf
│   ├── optical_report2.pdf
│   └── splicing_group1_timeslot-2.pdf
├── results/
│   └── plots/
├── src/
│   ├── analyze_ber.py
│   ├── analyze_splicing.py
│   └── analyze_otdr.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset Summary

### BER Measurement

The BER experiment measures receiver performance at 1550 nm using a 34 Mbps BER tester. The received power decreases from approximately **-27.11 dBm** to **-30.18 dBm**, while BER increases from about **9.699E-09** to **2.434E-03**.

### Splicing / Transmission Loss

The fiber loss experiment compares attenuation for continuous and modulated signals at **1310 nm** and **1550 nm**. The continuous-wave received power values are better at 1550 nm, showing lower attenuation than at 1310 nm.

### OTDR Analysis

The OTDR experiment examines single-mode and multimode fibers, connector types, backscatter traces, dead zones, Fresnel reflections, splice losses, ghost reflections, and fiber breaks.

## Key Results

- The BER rises sharply as attenuation increases beyond approximately **24 dB**.
- The receiver sensitivity limit occurs near **-27.2 dBm**, with an estimated system budget of about **19 dB**.
- 1550 nm shows lower attenuation than 1310 nm for continuous-wave measurements.
- OTDR traces reveal launch-fiber dead zones, splice events around 25 m and 48 m, Fresnel reflections, ghost reflections, and a fiber cut/break event.

## How to Run

```bash
pip install -r requirements.txt
python src/analyze_ber.py
python src/analyze_splicing.py
python src/analyze_otdr.py
```

Generated plots are saved in:

```text
results/plots/
```

## Skills Demonstrated

- Optical communication fundamentals
- BER and receiver sensitivity analysis
- Fiber attenuation analysis
- OTDR trace interpretation
- Python data analysis with pandas and matplotlib
- Technical documentation for GitHub

## Notes

This project is based on academic lab reports from Hochschule Wismar University of Applied Sciences, Faculty of Engineering, Department of Electrical Engineering and Computer Science.
