/** Rendering adapter: all assessment and collection logic runs in Python. */
export async function investigate(fullNames, { token, saved = false } = {}) {
  if (fullNames.length !== 1) throw new Error("Assess one repository at a time.");
  let response;
  try {
    response = await fetch("/api/assessment", {
      method: "POST",
      headers: { "Content-Type": "application/json", ...(token ? { "X-GitHub-Token": token } : {}) },
      body: JSON.stringify({ repo: fullNames[0], saved }),
    });
  } catch {
    throw new Error("Start repocheck-web in a second terminal, then retry.");
  }
  let report;
  try { report = await response.json(); }
  catch { throw new Error("Assessment backend unavailable. Start repocheck-web and retry."); }
  if (!response.ok) throw new Error(report.error || "Assessment request failed.");
  return report;
}
