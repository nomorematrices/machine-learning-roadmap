# Lesson 1 · NLP, explainability và decision sequences

## Điều hướng lộ trình học và prerequisite

- **Bài học tiên quyết (Required prerequisite lessons):** [lesson_01_metrics_validation](../../09_model_evaluation/theory/lesson_01_metrics_validation.md), [lesson_03_attention_generation](../../10_deep_learning/theory/lesson_03_attention_generation.md), [lesson_01_python](../../01_python_programming/theory/lesson_01_python.md)
- **Khái niệm toán học liên quan (Related mathematical concepts):** TF-IDF, embeddings, permutation importance, Bellman updates.
- **Khái niệm lập trình liên quan (Related programming concepts):** text vectorizers, sklearn Pipelines, NumPy Q-table, PyTorch optional models.
- **Bài học nên học tiếp (Recommended next lessons):** [lesson_01_data_and_validation](../../../extensions/financial_ml/lessons/lesson_01_data_and_validation.md)
- Đạt quiz module không tự xác nhận prerequisite; hãy thể hiện kỹ năng ở bài được liên kết hoặc quay lại ôn và lưu bằng chứng.
## A. Mục tiêu học tập

So sánh tokenization, stemming, lemmatization, bag-of-words và embeddings; mô tả
self-attention model; dùng permutation importance/partial dependence đúng ngữ
cảnh; viết Q-learning bảng nhỏ và giải thích DQN/policy gradient/actor-critic.

## B. Kiến thức tiên quyết

Supervised evaluation, neural-network/attention shapes, probability và Python
arrays/dicts.

## C. Trực giác

NLP bắt đầu từ quy ước chia text thành units (tokens), sau đó biến tokens thành
numeric features. Stemming cắt hậu tố bằng heuristic; lemmatization dùng ngữ
cảnh/ngữ pháp để tìm lemma; tokenization khác nhau làm thay đổi vocabulary.
Embedding ánh xạ token/entity thành vector để biểu diễn similarity đã học.

Explainable AI (XAI) hỏi model dùng tín hiệu nào cho một prediction. Permutation
importance đo score giảm khi xáo một feature trên held-out data; correlated
features có thể che nhau. Partial dependence trung bình response khi đặt một
feature về các giá trị; extrapolation/correlation làm đồ thị đánh lừa. Explanation
là diagnostic, không chứng minh causal relationship.

Reinforcement learning (RL) chọn action theo state, nhận reward và quan sát state
mới. Q-learning cập nhật ước lượng action value từ reward cộng discounted future
value. DQN dùng neural net/replay/target network để scale Q-learning; policy
gradient optimize policy trực tiếp; actor-critic học policy (actor) cùng value
baseline (critic). Reward design, exploration, off-policy instability và
simulation-to-world gap là failure modes.

## D. Nền tảng toán học

Token sequence `t₁…t_T` → embedding matrix `(T,d)` → attention layers (module 10)
→ prediction. Vocabulary/OOV/context length ảnh hưởng coverage. Với TF-IDF,
weight term tăng theo tần suất document và giảm khi ubiquitous.

Tabular permutation importance cho feature `j`:
`I_j = score(X,y) − score(permute(X_j),y)`. Dùng validation/test theo diagnostic
protocol; lặp permutations để đo biến động. Đây là model reliance dưới phân phối
đánh giá, không phải causal effect.

Q-learning:
`Q(s,a) ← Q(s,a)+α[r+γ max_a' Q(s',a')−Q(s,a)]`, với learning rate `α`,
discount `γ`, reward `r`. Terminal transition target chỉ là `r`; không bootstrap
từ state sau. Epsilon-greedy exploration chọn action ngẫu nhiên xác suất `ε`,
nếu không chọn action có Q lớn nhất. Q table chỉ phù hợp state/action space nhỏ.

## E. Triển khai bằng Python

```python
import numpy as np

q_values = np.zeros((3, 2))  # 3 states, 2 actions
state, action, reward, next_state = 0, 1, 1.0, 1
alpha, gamma = 0.5, 0.9
target = reward + gamma * np.max(q_values[next_state])
q_values[state, action] += alpha * (target - q_values[state, action])
print(q_values[0].tolist())  # [0.0, 0.5]
```

For text baseline, `CountVectorizer`/`TfidfVectorizer` can be put in a scikit-learn
pipeline. For learned embeddings/attention, use PyTorch; advanced pretrained models
need separate compute/data and are outside the CPU introduction.

## F. Tự cài đặt và dùng thư viện

Toy Q table exposes Bellman update. Gymnasium environment libraries handle state
transitions, while PyTorch handles DQN function approximation. Text normalization
can be hand-inspected; tokenizers should match the model vocabulary for pretrained
use. Do not mix tokenization from incompatible checkpoints.

## G. Ví dụ thực tế

Offline notebook tokenizes simple Vietnamese/English sentences for demonstration,
compares stem/lemma conceptually, then fits TF-IDF baseline. A toy gridworld shows
Q values changing after a reward. Results demonstrate workflow only, not NLP
quality or real-world agent safety.

## H. Lỗi thường gặp

- Coi stem luôn là từ đúng trong từ điển, hoặc nghĩ lemma chỉ là cắt hậu tố.
- Fit vocabulary trên toàn bộ văn bản trước khi chia train/test.
- Gọi feature importance là giải thích nhân quả.
- Tin permutation importance tuyệt đối khi các cột tương quan.
- Quên terminal state trong Q target hoặc không cho agent khám phá action.
- Xem reward cao trong simulator là bằng chứng RL an toàn khi triển khai.

## I. Bài tập

Làm đủ ba mức độ trong `exercises/exercises.md`.

## J. Lời giải

Lời giải về split, XAI, tokenization và RL nằm ở `solutions/solutions.md`.

## K. Kiểm tra kiến thức

1. Permutation importance cho biết điều gì, và không thể kết luận điều gì?
2. Vì sao vocabulary chỉ được fit trên train?
3. Gamma có vai trò gì trong Q-learning?
4. Actor và critic học thành phần nào?

## L. Đọc thêm

- [scikit-learn permutation importance](https://scikit-learn.org/stable/modules/permutation_importance.html)
- [Hugging Face NLP course](https://huggingface.co/learn/nlp-course/)
- [Spinning Up: RL introduction](https://spinningup.openai.com/en/latest/spinningup/rl_intro.html)

## SHAP và giải thích prediction cục bộ

SHAP (SHapley Additive exPlanations) dùng Shapley value từ game theory để phân
bổ chênh lệch giữa prediction và một baseline cho các feature. Với tập feature
`N` có `M` phần tử, marginal contribution của feature i được trung bình trên
mọi thứ tự mà i có thể được thêm vào:

`φ_i = Σ_{S⊆N\{i}} |S|!(M−|S|−1)!/M! · [v(S∪{i})−v(S)]`.

`v(S)` là giá trị model/utility khi biết coalition S theo quy ước background đã
chọn. Tính chất local accuracy yêu cầu `baseline + Σ_i φ_i = prediction` trong
định nghĩa giải thích tương ứng. Nó là phân rã của prediction, không phải tác
động nếu can thiệp thật vào feature.

Ví dụ hai feature có `v(S)=|S|/2`. Với mỗi feature, thêm vào coalition rỗng làm
giá trị tăng .5 và thêm khi feature còn lại đã có cũng tăng .5. Shapley average
do đó `.5` cho mỗi feature; baseline 0 cộng hai contribution ra prediction 1.
Ví dụ toy này bỏ qua phụ thuộc/correlation; công cụ thực tế cần chọn
background/reference distribution và semantics cho feature thiếu.

| Phương pháp | Câu hỏi gần đúng | Cảnh báo chính |
|---|---|---|
| Permutation importance | Score model giảm bao nhiêu khi xáo cột trên evaluation data? | Feature tương quan thay thế nhau; không cho local explanation. |
| Partial dependence | Trung bình prediction thay đổi thế nào khi đặt feature về một giá trị? | Kết hợp feature ngoài support có thể tạo điểm dữ liệu phi thực tế. |
| SHAP | Feature contribution nào phân rã một prediction so với baseline đã chọn? | Phụ thuộc background, cách xử lý feature phụ thuộc và loại explainer. |

TreeSHAP khai thác cấu trúc tree để tính nhanh contribution theo giả định của
explainer; KernelSHAP xấp xỉ model-agnostic contribution nhưng có thể tốn kém.
Correlated features làm attribution phụ thuộc việc conditional hay interventional
semantics được dùng. Nếu explanation quan trọng, thử nhiều background sample,
kiểm tra stability qua seed, xem ví dụ đúng/sai và đối chiếu với domain knowledge.
Không dùng attribution như chứng cứ nhân quả hoặc lời giải thích đầy đủ cho model.

## Thực hành NLP offline: tokenization, stemming, lemma và vector

Whitespace/regex tokenization là baseline dễ quan sát nhưng với tiếng Việt, một
từ ghép có thể gồm nhiều âm tiết cách nhau bằng dấu cách; vì vậy không nên mặc
định mỗi khoảng trắng là ranh giới từ đúng. Stemming là heuristic cắt đuôi;
lemmatization ánh xạ về lemma hợp lệ theo từ điển/ngữ cảnh. Cả hai cần cùng quy
ước với vocabulary của model. Embedding là vector dense học được cho token; ví
dụ bên dưới dùng vector giả tạo chỉ để giải thích thao tác lookup, không phải
embedding semantic đã train.

```python
import re

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

sentence = "Models connected devices; connecting models helps."
tokens = re.findall(r"[a-z]+", sentence.lower())


def toy_stem(token: str) -> str:
    """Minh họa heuristic tiếng Anh; không dùng cho NLP production."""
    for suffix in ("ing", "ed"):
        if token.endswith(suffix) and len(token) > len(suffix) + 2:
            return token[:-len(suffix)]
    return token


lemma_lookup = {"connected": "connect", "connecting": "connect"}
stems = [toy_stem(token) for token in tokens]
lemmas = [lemma_lookup.get(token, token) for token in tokens]
documents = ["connected device", "connecting model", "device model"]
vectorizer = TfidfVectorizer()
train_matrix = vectorizer.fit_transform(documents[:2])
test_vector = vectorizer.transform(documents[2:])
toy_embedding = {"model": np.array([0.2, -0.1]), "device": np.array([0.0, 0.4])}
print(tokens, stems, lemmas)
print(vectorizer.get_feature_names_out().tolist(), train_matrix.shape, test_vector.shape)
print(toy_embedding["model"])
assert test_vector.shape[0] == 1
assert toy_embedding["model"].shape == (2,)
```

Ví dụ stemmer trả `connect` cho `connecting`, nhưng một stemmer tổng quát có thể
tạo chuỗi không phải từ. Dictionary lemmatizer chỉ bao phủ hai dạng đã khai báo;
ngữ cảnh thực cần analyzer phù hợp ngôn ngữ. Vectorizer chỉ fit trên hai câu
train; câu test được transform bằng vocabulary đó. TF-IDF là sparse lexical
feature, không phải embedding dense học ngữ nghĩa. Hãy thử thêm từ test chưa xuất
hiện, kiểm tra OOV và quan sát cột nào được tạo.

