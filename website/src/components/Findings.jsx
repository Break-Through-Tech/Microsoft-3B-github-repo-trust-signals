import { useEffect, useState } from "react";

const RESEARCH = [
  {
    title: "Quiet repositories can still have documented downstream use",
    summary:
      "h11 and Rich had zero verified non-merge commits in a saved 90-day window, while other projects declared them as runtime dependencies.",
    limit:
      "These are six selected cases. A quiet window does not mean the project is abandoned or unsafe.",
    images: [
      { src: "/findings/activity-screen.png", alt: "Commit activity screen for six repositories, with h11 and Rich at zero." },
      { src: "/findings/downstream-use.png", alt: "Downstream projects that declare h11 and Rich as dependencies." },
    ],
  },
  {
    title: "Counterexamples exposed the limits of repository age",
    summary:
      "Age separation fell from AUC 0.976 to 0.708 after 30 older maintenance counterexamples were added.",
    limit:
      "These cohorts overlap, and the counterexamples were chosen because they were older and still maintained.",
    images: [
      { src: "/findings/age-limits.png", alt: "Chart showing age separation dropping after older maintenance counterexamples were added." },
    ],
  },
  {
    title: "Development after viral attention varied by project",
    summary:
      "OpenClaw had commits in all eight observed follow-up weeks. DeepSeek-R1 had commits in four.",
    limit:
      "Stars measure attention. Commit counts do not prove code quality, and the two projects differ in purpose and scale.",
    images: [
      { src: "/findings/viral-comparison.png", alt: "Weekly comparison of OpenClaw and DeepSeek-R1 after a surge in attention." },
    ],
  },
  {
    title: "The export preserves unknown counts as unknown",
    summary:
      "For Ripgrep, the tool records an observed minimum of 24 commits and leaves the exact count empty.",
    limit:
      "This is a saved example of how incomplete history is stored. It is not a live count from today.",
    images: [
      { src: "/findings/unknown-counts.png", alt: "Saved export showing Ripgrep's lower bound of 24 and a null exact count." },
    ],
  },
  {
    title: "Documented alternatives and recorded forks are different relationships",
    summary:
      "The map shows three documented OpenClaw relationships and one fork that GitHub records.",
    limit:
      "A sentence in a README does not prove the code was copied. A fork field does not prove a project was the first one written.",
    images: [
      { src: "/findings/provenance-map.png", alt: "Provenance map separating documented project relationships from a recorded GitHub fork." },
    ],
  },
  {
    title: "Daily timing conclusions depend on day boundaries",
    summary:
      "Re-binning the same REA commits into UTC−12, UTC, and UTC+14 changes the daily curve.",
    limit:
      "These time zones are a sensitivity check. They do not prove which event came first.",
    images: [
      { src: "/findings/time-boundaries.png", alt: "Daily REA commit curves under three different day boundaries." },
    ],
  },
  {
    title: "Several popularity metrics repeat the same information",
    summary:
      "Fork count and network count had a displayed correlation of 1.00. Stars, forks, and subscribers were also strongly correlated.",
    limit:
      "The 1.00 is rounded and comes from this sample. Correlation alone does not say which field to drop.",
    images: [
      { src: "/findings/popularity-correlation.png", alt: "Heatmap of correlations among stars, forks, subscribers, and network size." },
    ],
  },
  {
    title: "The original labels were strongly imbalanced by age",
    summary:
      "In the first sample of 106 repositories, the 10+ year group had 48 good repositories and no uncertain ones.",
    limit:
      "This is the original sample, not the later 240-repository model set.",
    images: [
      { src: "/findings/age-imbalance.png", alt: "Age groups showing good and uncertain repository counts." },
    ],
  },
  {
    title: "Signals behaved differently across repository age groups",
    summary:
      "In the 2–5 year column, days since the last push is 0.19 and open issues are 0.79. Stars and forks are about 0.62.",
    limit:
      "A raw score of 0.19 is strong separation in the reverse direction, about 0.81. This heatmap uses raw AUC, so its colors differ from the earlier chart. The age groups are small.",
    images: [
      { src: "/findings/age-signals.png", alt: "Heatmap of signal separation across repository age groups." },
    ],
  },
];

const MODEL = [
  {
    title: "The label model scored very high on one holdout",
    summary:
      "On a 48-repository test split, accuracy was 0.9375. The curve is labeled AUC 1.00. It correctly kept 31 good repositories and missed none, while calling 3 bad repositories good.",
    limit:
      "The notebook treats this score as too high. Later checks point to features such as days since the last release leaking the label.",
    images: [
      { src: "/findings/model-roc.png", alt: "Confusion matrix and ROC curve for the repository label model." },
    ],
  },
  {
    title: "Some model inputs repeat the label instead of explaining trust",
    summary:
      "Contributor count pushed the score toward good. Days since the last release pushed it the other way and was flagged as leakage.",
    limit:
      "These coefficients describe agreement with the team's saved labels. They are not a trust score for a new repository.",
    images: [
      { src: "/findings/model-coefficients.png", alt: "Logistic regression coefficients, with days since last release marked as leakage." },
    ],
  },
];

function FindingCard({ finding }) {
  return (
    <li className="chart-card">
      <h3>{finding.title}</h3>
      <p>{finding.summary}</p>
      <div className="chart-figures">
        {finding.images.map((image) => (
          <img key={image.src} src={image.src} alt={image.alt} />
        ))}
      </div>
      <p className="chart-limit">{finding.limit}</p>
    </li>
  );
}

export function Findings() {
  const [sources, setSources] = useState([]);
  const [sourceError, setSourceError] = useState("");
  useEffect(() => {
    let active = true;
    fetch("/api/methodology").then((response) => {
      if (!response.ok) throw new Error();
      return response.json();
    }).then((body) => { if (active) setSources(body.sources); })
      .catch(() => { if (active) setSourceError("Research links are unavailable. Start repocheck-web and retry."); });
    return () => { active = false; };
  }, []);
  return (
    <section className="findings" aria-label="Team findings">
      <div className="findings-head">
        <p className="eyebrow">Team findings</p>
        <h2>Research behind the tool</h2>
        <p>What was the team able to find to support this tool? Here is our research.</p>
      </div>

      <h3 className="findings-group">Repository research</h3>
      <ul className="chart-list">
        {RESEARCH.map((finding) => (
          <FindingCard key={finding.title} finding={finding} />
        ))}
      </ul>

      <h3 className="findings-group">Model check</h3>
      <p>Historical notebook charts below used a contributor/release-derived target. They describe an earlier experiment. The Detector view shows the preserved label-agreement model and its own version.</p>
      <ul className="chart-list">
        {MODEL.map((finding) => (
          <FindingCard key={finding.title} finding={finding} />
        ))}
      </ul>
      <h3 className="findings-group">Commit-pinned research references</h3>
      {sourceError ? <p>{sourceError}</p> : null}
      <ul>{sources.map((source) => <li key={source.id}>
        <a href={source.url} target="_blank" rel="noreferrer">{source.title}</a>
        <p>{source.description}</p>
      </li>)}</ul>
    </section>
  );
}
