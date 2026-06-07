import random
from typing import List
import networkx as nx
from gensim.models import Word2Vec
from tqdm import tqdm


def generate_random_walks(G: nx.Graph, nodes: List[str], walk_length: int = 30, num_walks: int = 10) -> List[List[str]]:
    walks = []
    for _ in range(num_walks):
        random.shuffle(nodes)
        for node in nodes:
            walk = [node]
            while len(walk) < walk_length:
                cur = walk[-1]
                neighbors = list(G[cur])
                if neighbors:
                    walk.append(random.choice(neighbors))
                else:
                    break
            walks.append(walk)
    return walks


def train_node2vec_embeddings(G: nx.Graph, embedding_dim: int = 128, walk_length: int = 30, num_walks: int = 10, window: int = 5, epochs: int = 5, workers: int = 1):
    nodes = list(G.nodes())
    walks = generate_random_walks(G, nodes, walk_length=walk_length, num_walks=num_walks)
    # Word2Vec expects list of lists of str
    model = Word2Vec(sentences=walks, vector_size=embedding_dim, window=window, min_count=0, sg=1, workers=workers, epochs=epochs)
    embeddings = {str(node): model.wv[str(node)].tolist() for node in nodes if str(node) in model.wv}
    return embeddings, model
