# Statistical Engineering & Simulation

## 📌 Project Overview
This project builds a pure Python statistical engine from scratch and applies it to real-world-style data analysis and probabilistic simulation.

It demonstrates:
- Core statistical computations
- Robust data handling
- Monte Carlo simulation
- The Law of Large Numbers (LLN)

---

## ⚙️ Features

### Descriptive Statistics
- Mean
- Median (handles even & odd datasets)
- Mode (supports multimodal datasets)

### Dispersion Metrics
- Population Variance
- Sample Variance (Bessel’s Correction)
- Standard Deviation

### Data Analysis
- Outlier Detection using standard deviation thresholds

### Simulation
- Monte Carlo simulation of server failures
- Empirical validation of probability theory

---

## 🧮 Mathematical Logic

### Variance
Variance measures how far data points deviate from the mean.

- **Population Variance**  
  σ² = Σ(x - μ)² / n  

- **Sample Variance (Bessel’s Correction)**  
  s² = Σ(x - x̄)² / (n - 1)

Bessel’s correction (n - 1) is used to reduce bias when estimating population variance from a sample.

---

### Median
- Odd number of elements → middle value  
- Even number of elements → average of the two middle values  

---

## 📊 Statistical Insight

Outlier detection identifies values that are significantly far from the mean using standard deviation.

In datasets like startup salaries:
- A few extremely high salaries can skew the mean
- Standard deviation helps reveal how spread out or volatile the data is

👉 This shows why relying only on the mean can be misleading.

---

## 🎲 Law of Large Numbers (LLN)

The Monte Carlo simulation models a server with a **4.5% daily failure probability**.

### Key Insight:
As the number of simulated days increases:
- The observed crash rate converges toward the true probability (0.045)

### Example:
- Small sample (e.g., 10–100 days) → highly variable results  
- Large sample (e.g., 10,000+ days) → stable and accurate results  

👉 This demonstrates that **larger sample sizes produce more reliable estimates**, while small datasets are dominated by randomness.

---

## 🗂️ Project Structure


statistical_engine/
│
├── data/ # Mock dataset (startup salaries)
├── src/ # Core implementation
│ ├── stat_engine.py
│ └── monte_carlo.py
├── tests/ # Unit tests using unittest
├── main.py # Entry point
└── README.md


---

## 🚀 Setup & Execution

```bash
git clone https://github.com/Ale-chamada/Statistical-Engineering-Simulation-Assessment
cd statistical_engine
python main.py
🧪 Running Tests
python -m unittest discover tests