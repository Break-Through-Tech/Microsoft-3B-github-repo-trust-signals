# GitHub Repository Trust Signals

### 👥 **Team Members**

| Name             | GitHub Handle | Contribution                                                             |
|------------------|---------------|--------------------------------------------------------------------------|
| Ethan Kemeny | [@e-kemeny](https://github.com/e-kemeny) | Led exploratory data analysis (EDA) and temporal analysis across 166 GitHub repositories, evaluated maintenance counterexamples, and documented findings with charts in [PR #11](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/pull/11). |
| Vidal Bickersteth   | [@vidalb1](https://github.com/Vidalb1)   | Manages all Model evaluations and computed logistic regression on the 240+ finalized GitHub Repos and strong features identified, evaluated train test splits (80/20) and calculated precision, AUC, Accuracy, F1, and recall scores [M3 #19](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/issues/19) [Microsoft 3B Project Board](https://github.com/orgs/Break-Through-Tech/projects/163/views/2)  |
| Zara Rahim | [@zararahim](https://github.com/zararahim) | Data preprocessing, feature engineering, model integration, and website/CLI testing |
| Elizabeth Chanda | [@elizabethchanda27](https://github.com/elizabethchanda27)      | Designed and developed the Original Repository Detector website, contributing to its CLI implementation, research visualizations, and model-based composite score integration. Developed contributor-level trust signals through data collection, exploratory data analysis (EDA), visualization, and feature engineering for machine learning integration. Expanded the dataset by researching high-visibility and viral GitHub repositories. |
| Chris Park       | @chrispark    | Model evaluation, performance analysis, results interpretation           |
| Darren Chen | [@chenfenlei](https://github.com/chenfenlei) | Built the shared Python library and CLI to consolidate team datasets, validate inputs, preserve missing values and measured zeros, and generate validation reports. Added temporal data integration and automated tests. [PR #21](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/pull/21). |
---

## 🎯 **Project Highlights**

- Analyzed a finalized dataset of approximately 240 public GitHub repositories from the Team 3A and Team 3B repository lists.
- Tested repository age, time since the last push, contributor count, releases, forks, licenses, and merged pull requests as potential trust signals using logistic regression.
- Found that repository age and activity were useful signals, but they should not be interpreted alone because newer or less frequently updated repositories may still be legitimate.
- Developed an interpretable logistic regression model to estimate how closely a repository matches known-good examples.
- Produced a 0–100 exploratory score that summarizes the model’s estimate for each repository.
- Generated feature-based explanations showing how repository activity, maintenance, contributors, releases, forks, licenses, and pull requests influenced each score.
- Implemented live GitHub API collection, feature preprocessing, missing-value handling, retry support, checkpointing, and contributor pagination to support scoring new repositories.

---

## 👩🏽‍💻 **Setup and Installation**

### 1. Clone the repository

```bash
git clone https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals.git
cd Microsoft-3B-github-repo-trust-signals
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -e .
pip install jupyter pandas numpy scikit-learn matplotlib seaborn requests
```

### 4. Start Jupyter Notebook

```bash
jupyter notebook
```

Open the notebook you want to run from the Jupyter interface.

### 5. GitHub API Token

A GitHub token is optional but recommended because it increases the GitHub API rate limit when collecting repository data.

To create a token:

1. Visit [GitHub Personal Access Tokens](https://github.com/settings/personal-access-tokens/new).
2. Create a fine-grained personal access token.
3. Select access to public repositories.
4. Copy the token.
5. Add it to the notebook when prompted or set it as an environment variable.

```bash
export GITHUB_TOKEN="your_token_here"
```

**Important:** Never commit, upload, or share your GitHub token.

---

## 💻 **Command-Line Interface**

The command-line interface is available in a separate repository:

[**Original Repo Detector CLI**](https://github.com/elizabethchanda27/original-repo-detector)

### Setup

```bash
git clone https://github.com/elizabethchanda27/original-repo-detector.git
cd original-repo-detector
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the CLI and its dependencies:

```bash
pip install -e .
```

### Use the CLI

Run the detector by providing a GitHub repository in `owner/name` format:

```bash
repo-detector owner/repository
```

Example:

```bash
repo-detector tensorflow/tensorflow
```

The CLI checks GitHub’s public repository records and reports whether the repository is:

- An original repository
- A fork
- Generated from a template
- Not found

It also displays the repository’s supporting GitHub evidence and logistic regression trust estimate when the required repository features are available.

## 🏗️ **Project Overview**

This Microsoft-sponsored Break Through Tech AI Studio project investigates which signals can help developers assess the trustworthiness of public GitHub repositories. Using public GitHub data, we analyzed repository activity, maintenance history, community participation, releases, forks, licenses, and pull requests.

The project is part of the Break Through Tech AI Studio program, where students work with industry partners on real-world machine learning challenges. Our goal was to develop an interpretable logistic regression model that produces an exploratory 0–100 score for new repositories.

The website and command-line interface allow users to enter a public GitHub repository, collect its current GitHub data, calculate the required features, and view the model’s score and strongest feature contributions. This gives developers additional evidence to inspect when researching unfamiliar repositories.

The project is especially relevant as the number of GitHub repositories and coding-agent-generated projects continues to grow. However, the score is not a definitive safety or maliciousness classification. It is intended to support human review and help users understand which repository signals influenced the model’s estimate.

---

## 📊 **Data Exploration**

For the preliminary activity analysis, we used a fixed snapshot of 166 public GitHub repositories: 112 known-good repositories and 54 comparison examples. The comparison group included 30 older repositories selected for maintenance concerns. We checked for duplicate repositories and missing metadata, then compared repository age and time since the last push across groups.

For the final analysis, we combined the Team 3A and Team 3B repository lists into a consolidated dataset of 240 repositories: 142 Good and 98 Uncertain. GitHub repository and contributor data were collected through the GitHub REST API and stored in CSV format.

We explored repository age, recent activity, contributor count, merged pull requests, releases, forks, licenses, and other repository-level features. Most features had more than 97% coverage across the dataset. Days since last release had the lowest coverage at 74.6%, so missing release values were handled during preprocessing.

Our analysis showed that contributor count, merged pull requests, and days since the last commit were among the strongest individual signals. Repository age initially appeared to be a strong signal, but its AUC decreased from 0.976 to 0.708 after the dataset was expanded. This showed that repository age alone was not a reliable measure of trustworthiness.

### Visualizations

#### Repository Signals by Age Group

![Repository age signal heatmap](data/findings/repository-age-signal-heatmap.png)

This heatmap compares repository signals across different age groups. It shows how popularity, activity, and repository characteristics vary depending on repository age.

#### Repository Activity

![Non-merge commits during the 90-day window](data/findings/non-merge-commits-90-day-window.png)

This chart compares default-branch non-merge commits during a frozen 90-day period to examine repository maintenance activity.

#### Preliminary Separability of Individual Signals

![Preliminary separability of individual signals](data/findings/individual-signal-auc.png)

This chart compares the individual AUC values of the repository features. Contributor count, merged pull requests, and days since the last commit were among the strongest individual signals, while license status was weaker.

---

## 🧠 **Model Development**

We developed and evaluated logistic regression models using repository activity, maintenance history, contributor behavior, releases, forks, licenses, and pull requests. Logistic regression was selected because it provided interpretable feature contributions that could be integrated into the final website and CLI.

We first trained a baseline model using 106 repositories, then expanded the dataset to more than 240 repositories by combining the Team 3A and Team 3B datasets. The finalized model used the approved GitHub signals after comparing feature performance and investigating possible leakage.

The data was divided into training and testing sets, and the features were preprocessed using missing-value handling and standard scaling. We evaluated the models using AUC, accuracy, precision, recall, F1-score, confusion matrices, and ROC curves. Several individual signals achieved AUC scores above 0.80, while repository age decreased from an AUC of 0.976 to 0.708 as the dataset expanded.

Contributor count, merged pull requests, and days since the last commit were among the strongest individual signals. License status alone was a weak signal, with an AUC close to random performance. We also found that `days_since_last_release` had only 74.6% coverage, making it the main missing-data concern.

During evaluation, we identified that `days_since_last_release` and `forks_checked` could inflate model performance. After removing these features, the model metrics improved significantly and provided a more reliable basis for the final composite score. The final logistic regression model was integrated into the website and CLI to score live repositories and display the features contributing to each estimate.


---
## 📈 **Results & Key Findings**

In our preliminary analysis of 166 GitHub repositories, repository age initially appeared to be a strong predictor. However, after adding 30 older repositories selected for maintenance concerns, its AUC decreased from 0.976 to 0.708. This showed that repository age alone was not a reliable measure of repository trustworthiness.

Using the consolidated dataset of 240 repositories, contributor count, merged pull requests, and days since the last commit were among the strongest individual signals. License status alone was a weaker predictor, with an AUC close to random performance.

The finalized logistic regression model achieved 94% accuracy, 91% precision, 100% recall, and a 95% F1-score for the Good repository class. The model correctly identified all 31 Good repositories in the test set, while three repositories from the other class were incorrectly classified as Good.

We also evaluated the model using a temporal split. The advanced validation split achieved 88% accuracy and a 0.9675 ROC-AUC, while the test partition achieved 85% accuracy and a 0.9517 ROC-AUC. These results show that the model performed well when evaluated on repository groups separated by time.

The model showed that contributor activity, repository age, merged pull requests, and recent activity contributed strongly to the final estimate. However, the results also showed that some scores and AUC values were inflated by feature overlap and dataset construction. For this reason, the score is presented as an exploratory estimate based on the study dataset rather than a definitive safety classification.

### Visualizations

#### Final Model Confusion Matrix and ROC Curve

![Final logistic regression confusion matrix and ROC curve](data/findings/final-model-confusion-matrix-roc.png)

#### Model Feature Contributions

![Logistic regression feature coefficients](data/findings/logistic-regression-feature-coefficients.png)

#### Baseline and Advanced Confusion Matrices

![Baseline and advanced confusion matrices](data/findings/baseline-advanced-confusion-matrices.png)

---

## 🚀 **Next Steps**
- Test the model on a larger and more diverse set of repositories.
- Include well-maintained repositories with infrequent updates.
- Improve preprocessing and handling of missing GitHub data.
- Evaluate whether the model is biased toward older or more popular repositories.
- Compare logistic regression with additional models.
- Improve score calibration and continue testing the website and CLI.
- Use historical GitHub data to evaluate how stable repository scores are over time.
- Continue reviewing limitations, including changing GitHub data, missing values, and potential bias against newer or smaller repositories.

---

## 📝 License

This project is licensed under the [MIT License](https://opensource.org/license/mit/).

---

## 📄 **References**

- [GitHub REST API Documentation](https://docs.github.com/en/rest)
- [GitHub Projects Documentation](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)
- [Six Million Suspected Fake Stars in GitHub](https://arxiv.org/abs/2412.13459)
- [Inside GitHub's Fake Star Economy](https://awesomeagents.ai/news/github-fake-stars-investigation/)
- [Vouch](https://github.com/mitchellh/vouch)
- [StarScout](https://github.com/hehao98/StarScout)

---

## 🙏 **Acknowledgements** 

We thank David Koleczek for his guidance as our Challenge Advisor, Sai Duddu for his support as our AI Studio Coach, and Break Through Tech and Microsoft for providing the project opportunity and real-world challenge context.
