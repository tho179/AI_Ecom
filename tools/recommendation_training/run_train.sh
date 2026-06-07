#!/bin/bash
pip install -r requirements.txt
python -c "import pandas as pd; import numpy as np; users = np.random.randint(1, 100, 1000); items = np.random.randint(1, 50, 1000); pd.DataFrame({'user_id': users, 'item_id': items, 'timestamp': np.arange(1000)}).to_csv('interactions.csv', index=False)"
python train_pipeline.py --input interactions.csv
