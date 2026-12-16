# Lesson prerequisite graph

This graph is lesson-level: a module checkbox does not imply mastery of every upstream skill. Required edges point from prerequisite to dependent lesson; recommended-next links are navigation suggestions and do not add graph edges.

```mermaid
flowchart LR
    L1["Lesson 1 · Một bài toán ML trông như thế nào?"]
    L2["Lesson 1 · Từ dòng lệnh đến hàm Python"]
    L3["Lesson 1 · Shape, vector và gradient"]
    L4["Lesson 2 · Logic, sets and counting"]
    L5["Lesson 3 · Calculus and gradient descent"]
    L6["Lesson 1 · Từ mẫu đến bất định"]
    L7["Lesson 2 · Sampling, estimates, and uncertainty"]
    L8["Lesson 1 · Thu thập dữ liệu có kiểm soát"]
    L9["Lesson 1 · Array shape và bảng dữ liệu"]
    L10["Lesson 1 · Quy trình ML không rò rỉ thông tin"]
    L11["Lesson 1 · Dự đoán giá trị và lớp"]
    L12["Lesson 2 · Linear regression from objective to prediction"]
    L13["Lesson 3 · Logistic regression and probability"]
    L14["Lesson 1 · Nhóm và nén dữ liệu không nhãn"]
    L15["Lesson 2 · K-means by hand and by implementation"]
    L16["Lesson 3 · PCA from variance to projection"]
    L17["Lesson 1 · Chọn cách đo chất lượng model"]
    L18["Lesson 1 · Neuron, forward pass và backpropagation"]
    L19["Lesson 2 · CNN và mô hình chuỗi"]
    L20["Lesson 3 · Attention, Transformer và mô hình sinh"]
    L21["Lesson 1 · NLP, explainability và decision sequences"]
    L22["Lesson 1 · OHLCV, returns, and time-aware validation"]
    L23["Lesson 2 · Long-only backtests, turnover, and costs"]
    L24["Lesson 3 · Uncertainty, conformal intervals, and drift"]
    L1 --> L2
    L1 --> L3
    L2 --> L3
    L1 --> L4
    L2 --> L4
    L3 --> L5
    L2 --> L5
    L2 --> L6
    L3 --> L6
    L6 --> L7
    L2 --> L8
    L2 --> L9
    L3 --> L9
    L8 --> L9
    L1 --> L10
    L2 --> L10
    L6 --> L10
    L9 --> L10
    L5 --> L11
    L6 --> L11
    L10 --> L11
    L5 --> L12
    L6 --> L12
    L10 --> L12
    L12 --> L13
    L6 --> L13
    L10 --> L13
    L3 --> L14
    L6 --> L14
    L9 --> L14
    L10 --> L14
    L14 --> L15
    L3 --> L15
    L9 --> L15
    L14 --> L16
    L3 --> L16
    L9 --> L16
    L7 --> L17
    L10 --> L17
    L13 --> L17
    L3 --> L18
    L5 --> L18
    L6 --> L18
    L13 --> L18
    L18 --> L19
    L18 --> L20
    L19 --> L20
    L17 --> L21
    L20 --> L21
    L2 --> L21
    L10 --> L22
    L6 --> L22
    L17 --> L22
    L22 --> L23
    L13 --> L23
    L17 --> L23
    L22 --> L24
    L23 --> L24
    L7 --> L24
```

## Lesson index

| Lesson | Required prerequisites | Recommended next |
|---|---|---|
| [lesson_01_ml_problem](../modules/00_introduction/theory/lesson_01_ml_problem.md) | None | [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md), [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) |
| [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md) | [lesson_01_ml_problem](../modules/00_introduction/theory/lesson_01_ml_problem.md) | [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_sources_formats](../modules/04_data_collection/theory/lesson_01_sources_formats.md) |
| [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md) | [lesson_01_ml_problem](../modules/00_introduction/theory/lesson_01_ml_problem.md), [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md) | [lesson_03_calculus_gradient_descent](../modules/02_mathematical_foundations/theory/lesson_03_calculus_gradient_descent.md), [lesson_01_numpy_pandas](../modules/05_data_science_libraries/theory/lesson_01_numpy_pandas.md) |
| [lesson_02_discrete_math](../modules/02_mathematical_foundations/theory/lesson_02_discrete_math.md) | [lesson_01_ml_problem](../modules/00_introduction/theory/lesson_01_ml_problem.md), [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md) | [lesson_01_sources_formats](../modules/04_data_collection/theory/lesson_01_sources_formats.md), [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) |
| [lesson_03_calculus_gradient_descent](../modules/02_mathematical_foundations/theory/lesson_03_calculus_gradient_descent.md) | [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md) | [lesson_02_linear_regression](../modules/07_supervised_learning/theory/lesson_02_linear_regression.md), [lesson_01_neural_networks](../modules/10_deep_learning/theory/lesson_01_neural_networks.md) |
| [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md) | [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md), [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md) | [lesson_02_sampling_inference](../modules/03_statistics_probability/theory/lesson_02_sampling_inference.md), [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) |
| [lesson_02_sampling_inference](../modules/03_statistics_probability/theory/lesson_02_sampling_inference.md) | [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md) | [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md), [lesson_03_uncertainty_drift](../extensions/financial_ml/lessons/lesson_03_uncertainty_drift.md) |
| [lesson_01_sources_formats](../modules/04_data_collection/theory/lesson_01_sources_formats.md) | [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md) | [lesson_01_numpy_pandas](../modules/05_data_science_libraries/theory/lesson_01_numpy_pandas.md) |
| [lesson_01_numpy_pandas](../modules/05_data_science_libraries/theory/lesson_01_numpy_pandas.md) | [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md), [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_sources_formats](../modules/04_data_collection/theory/lesson_01_sources_formats.md) | [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) |
| [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) | [lesson_01_ml_problem](../modules/00_introduction/theory/lesson_01_ml_problem.md), [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md), [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_numpy_pandas](../modules/05_data_science_libraries/theory/lesson_01_numpy_pandas.md) | [lesson_01_supervised_models](../modules/07_supervised_learning/theory/lesson_01_supervised_models.md), [lesson_01_clustering_reduction](../modules/08_unsupervised_learning/theory/lesson_01_clustering_reduction.md), [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md) |
| [lesson_01_supervised_models](../modules/07_supervised_learning/theory/lesson_01_supervised_models.md) | [lesson_03_calculus_gradient_descent](../modules/02_mathematical_foundations/theory/lesson_03_calculus_gradient_descent.md), [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) | [lesson_02_linear_regression](../modules/07_supervised_learning/theory/lesson_02_linear_regression.md), [lesson_03_logistic_regression](../modules/07_supervised_learning/theory/lesson_03_logistic_regression.md) |
| [lesson_02_linear_regression](../modules/07_supervised_learning/theory/lesson_02_linear_regression.md) | [lesson_03_calculus_gradient_descent](../modules/02_mathematical_foundations/theory/lesson_03_calculus_gradient_descent.md), [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) | [lesson_03_logistic_regression](../modules/07_supervised_learning/theory/lesson_03_logistic_regression.md), [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md) |
| [lesson_03_logistic_regression](../modules/07_supervised_learning/theory/lesson_03_logistic_regression.md) | [lesson_02_linear_regression](../modules/07_supervised_learning/theory/lesson_02_linear_regression.md), [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) | [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md), [lesson_01_nlp_xai_rl](../modules/11_advanced_machine_learning/theory/lesson_01_nlp_xai_rl.md) |
| [lesson_01_clustering_reduction](../modules/08_unsupervised_learning/theory/lesson_01_clustering_reduction.md) | [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_numpy_pandas](../modules/05_data_science_libraries/theory/lesson_01_numpy_pandas.md), [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md) | [lesson_02_kmeans](../modules/08_unsupervised_learning/theory/lesson_02_kmeans.md), [lesson_03_pca](../modules/08_unsupervised_learning/theory/lesson_03_pca.md) |
| [lesson_02_kmeans](../modules/08_unsupervised_learning/theory/lesson_02_kmeans.md) | [lesson_01_clustering_reduction](../modules/08_unsupervised_learning/theory/lesson_01_clustering_reduction.md), [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_numpy_pandas](../modules/05_data_science_libraries/theory/lesson_01_numpy_pandas.md) | [lesson_03_pca](../modules/08_unsupervised_learning/theory/lesson_03_pca.md), [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md) |
| [lesson_03_pca](../modules/08_unsupervised_learning/theory/lesson_03_pca.md) | [lesson_01_clustering_reduction](../modules/08_unsupervised_learning/theory/lesson_01_clustering_reduction.md), [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_01_numpy_pandas](../modules/05_data_science_libraries/theory/lesson_01_numpy_pandas.md) | [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md), [lesson_01_neural_networks](../modules/10_deep_learning/theory/lesson_01_neural_networks.md) |
| [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md) | [lesson_02_sampling_inference](../modules/03_statistics_probability/theory/lesson_02_sampling_inference.md), [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md), [lesson_03_logistic_regression](../modules/07_supervised_learning/theory/lesson_03_logistic_regression.md) | [lesson_01_neural_networks](../modules/10_deep_learning/theory/lesson_01_neural_networks.md), [lesson_01_nlp_xai_rl](../modules/11_advanced_machine_learning/theory/lesson_01_nlp_xai_rl.md), [lesson_01_data_and_validation](../extensions/financial_ml/lessons/lesson_01_data_and_validation.md) |
| [lesson_01_neural_networks](../modules/10_deep_learning/theory/lesson_01_neural_networks.md) | [lesson_01_linear_algebra_calculus](../modules/02_mathematical_foundations/theory/lesson_01_linear_algebra_calculus.md), [lesson_03_calculus_gradient_descent](../modules/02_mathematical_foundations/theory/lesson_03_calculus_gradient_descent.md), [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_03_logistic_regression](../modules/07_supervised_learning/theory/lesson_03_logistic_regression.md) | [lesson_02_cnn_sequences](../modules/10_deep_learning/theory/lesson_02_cnn_sequences.md) |
| [lesson_02_cnn_sequences](../modules/10_deep_learning/theory/lesson_02_cnn_sequences.md) | [lesson_01_neural_networks](../modules/10_deep_learning/theory/lesson_01_neural_networks.md) | [lesson_03_attention_generation](../modules/10_deep_learning/theory/lesson_03_attention_generation.md) |
| [lesson_03_attention_generation](../modules/10_deep_learning/theory/lesson_03_attention_generation.md) | [lesson_01_neural_networks](../modules/10_deep_learning/theory/lesson_01_neural_networks.md), [lesson_02_cnn_sequences](../modules/10_deep_learning/theory/lesson_02_cnn_sequences.md) | [lesson_01_nlp_xai_rl](../modules/11_advanced_machine_learning/theory/lesson_01_nlp_xai_rl.md) |
| [lesson_01_nlp_xai_rl](../modules/11_advanced_machine_learning/theory/lesson_01_nlp_xai_rl.md) | [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md), [lesson_03_attention_generation](../modules/10_deep_learning/theory/lesson_03_attention_generation.md), [lesson_01_python](../modules/01_python_programming/theory/lesson_01_python.md) | [lesson_01_data_and_validation](../extensions/financial_ml/lessons/lesson_01_data_and_validation.md) |
| [lesson_01_data_and_validation](../extensions/financial_ml/lessons/lesson_01_data_and_validation.md) | [lesson_01_workflow](../modules/06_machine_learning_fundamentals/theory/lesson_01_workflow.md), [lesson_01_uncertainty](../modules/03_statistics_probability/theory/lesson_01_uncertainty.md), [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md) | [lesson_02_portfolio_backtest](../extensions/financial_ml/lessons/lesson_02_portfolio_backtest.md) |
| [lesson_02_portfolio_backtest](../extensions/financial_ml/lessons/lesson_02_portfolio_backtest.md) | [lesson_01_data_and_validation](../extensions/financial_ml/lessons/lesson_01_data_and_validation.md), [lesson_03_logistic_regression](../modules/07_supervised_learning/theory/lesson_03_logistic_regression.md), [lesson_01_metrics_validation](../modules/09_model_evaluation/theory/lesson_01_metrics_validation.md) | [lesson_03_uncertainty_drift](../extensions/financial_ml/lessons/lesson_03_uncertainty_drift.md) |
| [lesson_03_uncertainty_drift](../extensions/financial_ml/lessons/lesson_03_uncertainty_drift.md) | [lesson_01_data_and_validation](../extensions/financial_ml/lessons/lesson_01_data_and_validation.md), [lesson_02_portfolio_backtest](../extensions/financial_ml/lessons/lesson_02_portfolio_backtest.md), [lesson_02_sampling_inference](../modules/03_statistics_probability/theory/lesson_02_sampling_inference.md) | End of track |
