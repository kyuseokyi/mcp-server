import numpy as np

def get_embedding(text):
    # 실제 배포 시에는 OpenAI, HuggingFace 등 실제 임베딩 모델로 교체하세요!
    np.random.seed(abs(hash(text)) % (2**32))
    return np.random.rand(384)