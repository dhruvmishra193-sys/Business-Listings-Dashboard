# Data dictionary
| Field | Type | Required | Meaning |
|---|---|---:|---|
| id | INT | Generated | Primary key |
| business_name | VARCHAR(255) | Yes | Business listing name |
| category | VARCHAR(120) | Yes | Business category |
| city | VARCHAR(120) | Yes | City |
| address | VARCHAR(500) | Yes | Address/locality |
| phone | VARCHAR(40) | No | Public phone if available |
| source | VARCHAR(80) | Yes | Dataset/source label |
| created_at | TIMESTAMP | Generated | Insert timestamp |
The included CSV has 500 synthetic demonstration records, not real businesses.
