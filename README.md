# Vauquois Tunnel Behavioral Analytics System

**A complete end-to-end analytics pipeline for analyzing user engagement patterns in museum experiences.**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Unreal Engine](https://img.shields.io/badge/Unreal%20Engine-5.6-orange.svg)](https://www.unrealengine.com/)

---

## Project Overview

This project implements a behavioral analytics system to compare two approaches to presenting historical artifacts in the Vauquois Tunnel museum experience:

- **Descriptive:** Traditional factual, educational presentations
- **Narrative:** Story-based, character-driven presentations

**Research Question:** Does narrative storytelling improve visitor engagement compared to descriptive presentations?

---

## Key Findings

Analysis of 6 user sessions (3 Descriptive, 3 Narrative) revealed significant differences:

### Coverage (Objects Interacted With)

- **Descriptive:** 1.67 / 3 objects (56% coverage)
- **Narrative:** 3.00 / 3 objects (100% coverage)
- **Improvement:** +80%
- **Statistical Significance:** p = 0.0101, Cohen's d = 3.055 (large effect)

**Result:** Narrative presentation significantly increases content engagement

### User Flow Consistency

- **Descriptive:** 33% followed most common path (random exploration)
- **Narrative:** 100% followed intended sequence (Lamp → Shovel → Shovel2)

**Result:** Narrative successfully guides users through designer-intended experience flow

### Interaction Patterns

**Descriptive Sessions:**

- Session 1: Shovel → Shovel2
- Session 2: Lamp → Shovel2
- Session 3: Shovel only
- **Pattern:** Random, incomplete exploration

**Narrative Sessions:**

- Session 1: Lamp → Shovel → Shovel2
- Session 2: Lamp → Shovel → Shovel2
- Session 3: Lamp → Shovel → Shovel2
- **Pattern:** Consistent, complete engagement

---

## System Architecture

```
┌─────────────────────────────────────┐
│      Unreal Engine (UE 5.6)         │
│                                     │
│  ┌──────────────────────────────┐  │
│  │  BP_AnalyticsManager         │  │
│  │  • Session tracking          │  │
│  │  • Event logging             │  │
│  │  • CSV generation            │  │
│  └──────────────────────────────┘  │
│               │                     │
│               ↓                     │
│      CSV Files (Session_*.csv)      │
└─────────────────┬───────────────────┘
                  │
                  ↓
┌─────────────────────────────────────┐
│     Python Analysis Pipeline        │
│                                     │
│  • Data loading & validation        │
│  • Behavioral metrics calculation   │
│  • Statistical analysis (t-tests)   │
│  • Comparative reporting            │
└─────────────────────────────────────┘
```

---

## Features

### Unreal Engine Implementation

- Real-time event logging system
- Attention zone detection (spatial proximity tracking)
- Interaction tracking (button presses, audio playback)
- Automated CSV export with session metadata
- C++ file I/O integration for Blueprint accessibility

### Python Analysis

- Automated data loading and validation
- Coverage analysis (% of objects interacted with)
- Engagement time calculation
- Interaction sequence tracking
- Statistical hypothesis testing (t-tests, effect sizes)
- Comparative reporting between conditions

---

## Installation

### Prerequisites

- Unreal Engine 5.6
- Python 3.8+
- Visual Studio 2022 (for C++ compilation)

### Python Setup

```bash
# Clone repository
git clone https://github.com/yourusername/vauquois-analytics.git
cd vauquois-analytics

# Install dependencies
pip install -r requirements.txt
```

**requirements.txt:**

```
pandas>=2.0.0
matplotlib>=3.7.0
scipy>=1.11.0
seaborn>=0.12.0
numpy>=1.24.0
```

---

## Usage

### Data Collection (Unreal Engine)

1. Open Vauquois Tunnels project in UE 5.6
2. Select `BP_AnalyticsManager` in World Outliner
3. Set `Experience Type` to "Descriptive" or "Narrative"
4. Play session
5. CSV automatically saves to `[Project]/Saved/Analytics/`

### Data Analysis (Python)

```bash
# Copy CSV files to analysis project
cp /path/to/UnrealProject/Saved/Analytics/*.csv data/raw/

# Run analysis
python3 simple_analysis.py data/raw/
```

**Output:** Comprehensive comparative analysis with statistics

---

## Metrics Tracked

| Metric                   | Definition                                     | Interpretation                         |
| ------------------------ | ---------------------------------------------- | -------------------------------------- |
| **Coverage**             | Number of unique objects interacted with (0-3) | Higher = more complete engagement      |
| **Engagement Time**      | Total time spent with audio content            | Higher = deeper engagement             |
| **Interaction Order**    | Sequence of button presses                     | Consistency indicates guided flow      |
| **Attention Conversion** | % of zone entries leading to interaction       | Effectiveness of attracting engagement |

---

## Technical Implementation

### C++ Analytics Helper

Custom Blueprint-callable function for file I/O:

```cpp
UFUNCTION(BlueprintCallable, Category = "Analytics")
static bool SaveStringToFile(const FString& String, const FString& Filename);
```

### Event Logging System

Events captured:

- `ZoneEntered` - Player enters attention zone
- `ZoneExited` - Player exits zone (with dwell time)
- `ButtonPressed` - User interaction initiated
- `AudioStarted` / `AudioCompleted` - Content engagement tracking

### Statistical Analysis

- Independent samples t-tests
- Cohen's d effect size calculation
- Significance testing (α = 0.05)

---

## Sample Output

```
VAUQUOIS TUNNEL BEHAVIORAL ANALYSIS
======================================================================

SAMPLE SIZE
  Descriptive sessions:  3
  Narrative sessions:    3

COVERAGE (Objects Interacted With)
  Descriptive:  1.67 / 3 objects
  Narrative:    3.00 / 3 objects
  Difference:   +1.33 objects
  Improvement:  +80.0%

  Statistical Analysis:
    t(4) = 4.583, p = 0.0101
    Cohen's d = 3.055 (large effect)
    Statistically significant (p < 0.05)

INTERACTION SEQUENCES
  Path Consistency:
    Descriptive: 33% follow same path
    Narrative:   100% follow same path
    Narrative provides more consistent user flow
```

---

## Applications

This system demonstrates:

- **Game Analytics:** Real-time behavioral tracking in game engines
- **UX Research:** Quantitative evaluation of design approaches
- **Data Pipeline:** End-to-end data collection and analysis
- **Statistical Analysis:** Rigorous hypothesis testing
- **Software Engineering:** C++/Blueprint integration, modular design

---

## Future Enhancements

- [ ] Real-time visualization dashboard
- [ ] Machine learning for engagement prediction
- [ ] Heatmap generation for spatial analysis
- [ ] Automated A/B testing framework
- [ ] Multi-location tracking throughout environment

---

## Author

**Timothy Suh**

- Institution: Virginia Tech
- Project: Vauquois Tunnel Museum Experience

---

**Last Updated:** January 2025
