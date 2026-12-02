import { Graph } from "./Graph.jsx";

function ResearchSources({ sources }) {
  return <ul>{sources.map((source) => (
    <li key={source.id}>
      <a href={source.url} target="_blank" rel="noreferrer">{source.title}</a>
      <p>{source.description}</p>
      <p>{source.limitation}</p>
      <small>{source.source_type} · {source.availability} · {source.author}</small>
    </li>
  ))}</ul>;
}

export function ReportView({ report }) {
  const model = report.assessment;
  const edges = report.relationships;
  const ids = [...new Set([report.repo, ...edges.flatMap((edge) => [edge.from, edge.to])])];
  const nodes = ids.map((id) => ({
    id, title: id, htmlUrl: "https://github.com/" + id, queried: id === report.repo,
    kicker: id === report.repo ? "Queried repository" : "Referenced project",
    subtitle: id === report.repo ? report.provenance.detail : "See edge evidence below",
  }));
  const release = report.release_data;
  return (
    <div className="result">
      <section className="verdict">
        <p className="eyebrow">{report.repo}</p>
        <h2>{model.status === "available" ? <>{model.score_0_100}<span className="score-scale"> / 100</span></> : "Model assessment unavailable"}</h2>
        <p>{model.meaning}</p>
        {model.status === "available" ? <>
          <p>Logistic regression · {model.model_version} · {model.evaluation_role}</p>
          <p>Inputs from {model.input_source}. Missing inputs: {model.missing_inputs.join(", ") || "None"}.</p>
          <details>
            <summary>Inspect the model inputs and contributions</summary>
            <ul>{model.contributions.map((row) => <li key={row.feature}>
              <strong>{row.feature.replaceAll("_", " ")}</strong>
              <p>Observed: {row.observed_value ?? "Unavailable"}.
                {row.imputed ? " Training median used: " + row.used_value + "." : ""}
                {" "}Contribution to log odds of the good label: {row.contribution_log_odds.toFixed(3)}.</p>
            </li>)}</ul>
          </details>
        </> : <p>{model.reason}</p>}
      </section>

      <section className="panel">
        <h3>Findings for this lookup</h3>
        <p>{report.mode === "saved" ? "Saved historical evidence" : "Live metadata with saved model inputs"}</p>
        <p>{report.provenance.detail}</p>
        <ul>{report.observations.map((line) => <li key={line}>{line}</li>)}</ul>
        <details><summary>Activity measurements and availability</summary>
          <ul>{report.research.metrics.map((row) => <li key={row.feature_name}>
            {row.feature_name}: {row.value ?? "Unavailable"}.
            {" "}Coverage: {row.coverage_status}.
            {" "}UTC window: {row.window_start_utc || "Unavailable"} to {row.window_end_exclusive_utc || "Unavailable"}.
          </li>)}</ul>
          <p>Saved model-row release state: {release.model_inputs.status}.</p>
          <p>{release.model_inputs.limitation}</p>
          {release.live_observation ? <p>Live release state: {release.live_observation.status}.</p> : null}
          <p>{release.preprocessing}</p>
        </details>
        <details><summary>Raw GitHub metadata</summary>
          <pre>{JSON.stringify(report.metadata, null, 2)}</pre>
        </details>
      </section>

      <section className="panel">
        <h3>Sources and relationships</h3>
        {edges.length ? <>
          <p>Solid arrows show recorded forks. Dashed arrows show templates. Dotted arrows show documented or downstream relationships.</p>
          <Graph nodes={nodes} edges={edges} />
        </> : <p>No relationship evidence in this lookup.</p>}
        <ul>{report.evidence_sources.map((source, index) => <li key={index}>
          <a href={source.url} target="_blank" rel="noreferrer">{source.title}</a>
          <p>{source.claim} · {source.evidence_type}</p>
        </li>)}</ul>
        <p>Dependency declarations establish declared use. Downstream adoption volume remains unmeasured.</p>
        <details><summary>Relevant methodology references</summary>
          <ResearchSources sources={report.sources} />
        </details>
      </section>

      <section className="panel">
        <h3>Methodology and limits</h3>
        <ul>{report.limitations.map((line) => <li key={line}>{line}</li>)}</ul>
        <details><summary>Browse the curated team research</summary>
          <ResearchSources sources={report.methodology} />
        </details>
      </section>
    </div>
  );
}
