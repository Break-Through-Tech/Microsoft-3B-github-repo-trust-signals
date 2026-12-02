# Curated research sources

The shared registry is src/gh_signals/resources/source_registry.json. Sources contain ID, title, description, repository URL, path, branch, inspected commit, topics, author, supported claims, type, limitation, availability status, and browser URL.

Default references point to inspected GitHub artifacts. Ethan's reviewed findings at eb65d76ea2c7cad37421f4ad985240f8465ffe16 replace repeated presentation references. They include method/code links and historical slide provenance. Their 0.925 versus 0.931 recency-AUC discrepancy remains documented.

Sources shows evidence about this lookup plus relevant methodology. Methodology exposes the full curated context. Historical studies never automatically become observations about a new repository. Pinned manifests and relationship maps remain inspectable.

## Update a reference

Inspect the file and record its full commit. Edit the registry JSON without changing interface code. Use existing topics from references.py, adding a topic-selection rule only when necessary. Keep the stable ID when updating a source. Prefer a full commit over a moving branch in the URL.

Verify paths against a local checkout with the commits already fetched:

    uv run python tools/check_references.py --checkout PATH_TO_TEAM_CHECKOUT

The command does not fetch or scan remote branches. Unavailable paths are reported with exit 1. Ordinary assessments use inspection-at-commit availability, not a fresh HTTP availability claim. Saved references remain available offline. Website loading failures are shown explicitly.

## Teammate integration

Add studies with supported claims and limits. Add measurements to a validated feature row with collection metadata. Changing the fitted feature set requires a separately evaluated artifact. Linking a study does not alter a score.

Live backend reads GitHub metadata and README commit dates. Documented alternatives use saved reviewed excerpts and immutable links. Current README content is not downloaded or executed.
