Recommendation Training Pipeline

This pipeline trains recommendation models (Node2Vec and LightGCN) from RetailRocket-style interaction data.

Main scripts:
- `data_preprocess.py` - load & split interactions into train/validation/test
- `graph_builder.py` - build item co-occurrence graph for Node2Vec
- `node2vec.py` - generate walks and train item embeddings via Word2Vec
- `lightgcn.py` - LightGCN model training with BPR loss
- `metrics.py` - evaluation metrics (Precision@K, Recall@K, NDCG@K)
- `train_pipeline.py` - orchestrates end-to-end pipeline

Run:
  python train_pipeline.py --input interactions.csv --user_col user_id --item_col item_id
