# SPE-UM Industrial Workshop 1: Data Analysis and Visualisation with Python

Hands-on workshop for Universiti Malaya students, organised by SPE-UM Student Chapter.
**Wed 30 Dec 2026, 2:00–5:00 PM · DK3, Blok U, Fakulti Kejuruteraan, Universiti Malaya**

Speaker: Ahmad Najmi bin Ariffin · [LinkedIn](https://www.linkedin.com/in/najmiariffin)

## The scenario

It is Monday, 8:00 AM. Field **TELUK-X** has six producers and production feels low.
Which wells underperform, and why? The data export is messy, and you have until 5 PM.

You will import, inspect, clean, transform and visualise the data in Python, then answer the question in pairs with a one-page chart pack.

## Start here (3 steps)

1. **Download the data:** [field_data.csv](https://raw.githubusercontent.com/booluckgmie/training/main/python/SPE-UM%20Workshop/field_data.csv) (right-click, Save link as).
2. **Open the notebook in Google Colab:**
   [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/booluckgmie/training/blob/main/python/SPE-UM%20Workshop/SPE-UM_Workshop_STUDENT.ipynb)
3. Run the first cell. When asked, choose `field_data.csv`.

## Files

| File | What it is |
|---|---|
| `SPE-UM_Workshop_STUDENT.ipynb` | The workshop notebook (blanks and deliberate bugs) |
| `field_data.csv` | The messy export you start with |
| `field_clean.csv` | Rescue file: if you get stuck on cleaning, upload this and use the 🆘 cell |
| `instructor/` | Solution notebook, facilitator notes and the data generator |

## About the data

TELUK-X is a **synthetic field** built to behave like a real one: decline, water breakthrough, downtime and messy exports. The workflow transfers directly to real data such as Equinor's open Volve dataset (check its licence) and Malaysian open data at [data.gov.my](https://data.gov.my) and [open.dosm.gov.my](https://open.dosm.gov.my).
