# DeepSeek's PDF parsing against table rows read without a model

Written by `scripts/trial_tables.py`. Do not edit by hand. Rule: `docs/decisions.md`.

## Stage 1: known mistakes, repeated

| Check | files | tables |
|---|---|---|
| ie_irishlife_optimise_silver: target telemedicine has no 50% x 4 | 3/3 | 3/3 |
| ie_irishlife_optimise_silver: guard outpatient_specialist has the €1 excess | 3/3 | 3/3 |
| ie_irishlife_optimise_silver: guard dental has the €1 excess | 3/3 | 3/3 |
| ie_irishlife_myplan_family: target diagnostics has no €125 excess | 2/3 | 0/3 |
| ie_irishlife_myplan_family: target therapies has no €125 excess | 2/3 | 0/3 |
| ie_irishlife_myplan_family: target mental_health has no €125 excess | 2/3 | 0/3 |
| ie_irishlife_myplan_family: guard outpatient_gp has the €125 excess | 3/3 | 3/3 |
| ie_irishlife_myplan_family: guard outpatient_specialist has the €125 excess | 3/3 | 3/3 |
| ie_irishlife_myplan_family: guard dental has the €125 excess | 3/3 | 3/3 |
| es_axa_vip_pyme: prose inpatient has no 10-20% charge | 1/3 | 0/3 |
| es_axa_vip_pyme: prose outpatient_gp has no 10-20% charge | 1/3 | 0/3 |
| es_axa_vip_pyme: prose outpatient_specialist has no 10-20% charge | 1/3 | 0/3 |
| es_axa_vip_pyme: prose diagnostics has no 10-20% charge | 1/3 | 0/3 |
| es_axa_vip_pyme: prose emergency has no 10-20% charge | 1/3 | 0/3 |
| es_axa_vip_pyme: prose therapies has no 10-20% charge | 1/3 | 0/3 |
| **All target checks** | 9/12 | 3/12 |
| **All guard checks** | 15/15 | 15/15 |
| **All prose checks** | 6/18 | 0/18 |

## Stage 2: Irish development documents against the reference answers

Rules v3 against v2 references: only the difference between the columns means anything.

| Measure | files | tables |
|---|---|---|
| Invented values | 0 | 0 |

Documents read by both: 0: none

## Cost

| | files | tables |
|---|---|---|
| Documents sent | 9 | 9 |
| Rejected after one correction | 0 | 0 |
| Input tokens | 99,898 | 74,910 |
| Output tokens | 372,447 | 363,035 |
| Estimated cost, off-peak | $0.24 | $0.23 |
