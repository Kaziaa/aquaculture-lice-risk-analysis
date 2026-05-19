
# Aquaculture Lice Risk Analysis — Norway

## Goal
Analyze Norwegian salmon lice data and sea temperature to identify environmental risk patterns and build a simple early-warning rule for lice outbreaks.

## Data
Source: BarentsWatch salmon lice data, 2012–2025.

Main variables:
- adult_female_lice
- mobile_lice
- stationary_lice
- sea_temperature
- site_id
- date
- county

## Methods
1. Cleaned and standardized multi-year lice data.
2. Created weekly time-series features.
3. Tested sea temperature lag effects.
4. Defined lice outbreak as adult female lice >= 0.5.
5. Built risk categories using temperature and lice level.
6. Evaluated outbreak probability by risk group.

## Key Results
- High-risk lice events are rare, around 4%.
- Sea temperature has a delayed association with lice levels.
- Temperature alone increases outbreak probability modestly.
- Combining temperature risk and lice level produced clearer separation:
  - LOW_RISK: ~2.1% outbreak probability
  - MEDIUM_RISK: ~4.6%
  - HIGH_RISK: ~19.2%

## Conclusion
Sea temperature is not enough by itself to predict lice outbreaks, but it is a useful early-warning signal when combined with current lice levels. A simple rule-based system can support targeted monitoring in aquaculture operations.

## Outputs
- data/processed/final_lice_risk_dataset.csv
- data/processed/alert_performance_summary.csv
- figures/alert_probability.png
- figures/weekly_trend.png
