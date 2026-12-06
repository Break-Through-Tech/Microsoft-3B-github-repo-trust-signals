# GitHub Repository Trust Signals

### 👥 **Team Members**

| Name             | GitHub Handle | Contribution                                                             |
|------------------|---------------|--------------------------------------------------------------------------|
| Ethan Kemeny | [@e-kemeny](https://github.com/e-kemeny) | Led exploratory data analysis (EDA) and temporal analysis across 166 GitHub repositories, evaluated maintenance counterexamples, and documented findings with charts in [PR #11](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/pull/11). |
| Vidal Bickersteth   | [@vidalb1](https://github.com/Vidalb1)   | Manages all Model evaluations and computed logistic regression on the 240+ finalized GitHub Repos and strong features identified, evaluated train test splits (80/20) and calculated precision, F1, and recall scores [M3 #19](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/issues/19) [Microsoft 3B Project Board](https://github.com/orgs/Break-Through-Tech/projects/163/views/2)  |
| Zara Rahim | [@zararahim](https://github.com/zararahim) | Data preprocessing, feature engineering, model integration, and website/CLI testing |
| Priya Mehta      | @pmehta       | Model selection, hyperparameter tuning, model training and optimization  |
| Chris Park       | @chrispark    | Model evaluation, performance analysis, results interpretation           |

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

<Please feel free to edit this as the project progresses>

Ensure that [uv](https://docs.astral.sh/uv/getting-started/installation/) is installed and available. Check with `uv --version`.

Create uv virtual environment and install dependencies:

```bash
uv sync --frozen --all-extras --all-groups
```

To update existing dependencies:

```bash
uv sync -U --all-extras --all-groups
```

### Code Quality

Format, lint, and type check (works for notebooks as well):

```bash
uv run ruff format && uv run ruff check --fix && uv run ty check
```

### Testing

Run tests:

```bash
uv run pytest
```

### GitHub API Token

This is optional but recommended. The [GitHub API client](src/gh_signals/github_client.py) can be provided authentication with your GitHub account for higher rate limits. There are a few options to do this:
- (Recommended) Install the [GH CLI](https://cli.github.com/) and run `gh auth token`
- Set a `GITHUB_TOKEN` environment variable
  - Go to [New fine-grained personal access token](https://github.com/settings/personal-access-tokens/new)
  - Name, description, expiration can be anything. Owner should be your account
  - Set Repository access to "Public repositories" and no permissions
  - Generate token
  - Copy and set it as an [environment variable](https://en.wikipedia.org/wiki/Environment_variable) on your system

**Important**: NEVER commit, include in a notebook, or share your token!

---

## 🏗️ **Project Overview**

This Microsoft-sponsored Break Through Tech AI Studio project investigates which signals help developers assess the trustworthiness of public GitHub repositories. We study repository activity, maintenance history, and other public GitHub data to identify signals that can support an assessment and give developers evidence they can inspect.

- How this project is connected to the Break Through Tech AI Program
- Your AI Studio host company and the project objective and scope
- The real-world significance of the problem and the potential impact of your work

---

## 📊 **Data Exploration**

For the preliminary activity analysis, we used a fixed snapshot of 166 public GitHub repositories: 112 known-good repositories and 54 comparison examples. The comparison group included 30 older repositories selected for maintenance concerns. We checked for duplicate repositories and missing metadata, then compared repository age and time since the last push across groups.

* The dataset(s) used: origin, format, size, type of data
* Data exploration and preprocessing approaches
* Insights from your Exploratory Data Analysis (EDA)
* Challenges and assumptions when working with the dataset(s)

**Potential visualizations to include:**

* Plots, charts, heatmaps, feature visualizations, sample dataset images

---

## 🧠 **Model Development**

We used logistic regression to test repository age and time since the last push as potential trust signals. We compared model performance across dataset versions to see how adding older repositories with maintenance concerns affected the results. This was a preliminary test of those two signals.

* Model(s) used (e.g., CNN with transfer learning, regression models)
* Feature selection and Hyperparameter tuning strategies
* Training setup (e.g., % of data for training/validation, evaluation metric, baseline performance)


---

## 📈 **Results & Key Findings**

In a snapshot of 166 GitHub repositories, repository age looked like a strong predictor until we added 30 older repositories selected for maintenance concerns. Recent push activity showed promise, but we selected some comparison repositories because development had slowed or stopped. We need to test that signal on repositories selected independently of their activity.

See the [dataset comparison chart in PR #11](https://github.com/Break-Through-Tech/Microsoft-3B-github-repo-trust-signals/pull/11/files) (`research_milestone1/figures/dataset_versions.png`).

**You might consider describing the following (as applicable):**

* Performance metrics (e.g., Accuracy, F1 score, RMSE)
* How your model performed
* Insights from evaluating model fairness

**Potential visualizations to include:**

* Confusion matrix, precision-recall curve, feature importance plot, prediction distribution, outputs from fairness or explainability tools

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

## 📝 **License**

Specify how your project can be used by others. Choose an appropriate license and link it here (e.g., MIT, Apache 2.0). Make sure your Challenge Advisor approves of the selected license type. 

**Example:**
This project is licensed under the MIT License.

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
