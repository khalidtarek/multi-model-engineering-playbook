# Publishing a New Public Repository

`PUBLIC_FILES.txt` is the exact allowlist. Build a clean directory from it;
never publish the surrounding workspace and never infer public files from
ignore rules alone. No commit or push is performed by the playbook.

## Build the allowlisted repository

From the playbook root, choose an empty destination outside the source
directory and copy each manifest entry while preserving its path:

```text
export PUBLIC_DEST="../multi-model-engineering-playbook-public"
mkdir -p "$PUBLIC_DEST"
while IFS= read -r path; do
  mkdir -p "$PUBLIC_DEST/$(dirname "$path")"
  cp "$path" "$PUBLIC_DEST/$path"
done < PUBLIC_FILES.txt
```

Before continuing, inspect `PUBLIC_DEST` and confirm it was empty. The copy
must not include credentials, environment files, volatile state, caches,
sessions, transcripts, logs, generated results, or private publication drafts.

Confirm exact membership from inside the destination:

```text
diff -u \
  <(sort PUBLIC_FILES.txt) \
  <(find . -type f \
      ! -path "*/__pycache__/*" \
      ! -name "*.pyc" \
      -print | sed "s#^./##" | sort)
```

The diff must be empty. This command uses Bash process substitution and creates
no comparison files inside the destination.

## Verify the clean copy

Run:

```text
python3 -m unittest discover -s tests -p "test_*.py"
python3 -m delegation_manager validate --all-public-templates
python3 -m delegation_manager eval run --suite offline
python3 -m delegation_manager eval run --suite replay
```

Then review:

- every path in the README repository map;
- every relative Markdown link;
- canonical HTTPS external references and absence of tracking parameters;
- the canonical unmodified AGPL license;
- absence of credentials, private paths, private repository identifiers,
  proprietary prompts, customer data, and fixed model pins;
- honest implementation limits and evaluation claims.

## Pre-push review

Initialize only the clean destination:

```text
git init
git branch -M main
xargs -a PUBLIC_FILES.txt git add --
git status --short
git diff --cached --stat
git diff --cached
```

Verify that the staged paths exactly match `PUBLIC_FILES.txt`. Configure the
public host, create a commit, create a remote, and push only after explicit
Owner approval. Avoid one-step repository-creation commands that hide the
staged review.

Recommended host controls:

- recognize the license as AGPL-3.0;
- protect the default branch;
- require pull-request review and passing tests;
- enable secret scanning and dependency/security alerts;
- use issue and pull-request templates that request evidence, proof, source
  attribution, and licensing implications;
- restrict release and administrative permissions.

## Hosted verification

After the Owner authorizes publication:

1. Open the README and every local documentation link.
2. Spot-check official external sources.
3. Confirm the host identifies AGPL-3.0.
4. Download a clean archive.
5. Compare archive membership with `PUBLIC_FILES.txt`.
6. Run the required release gate from the archive.
7. Confirm no cache, state, session, log, transcript, credential, or private
   publication asset appears.
8. Record the published commit and archive digest.

A hosted repository is not accepted merely because the push succeeded.

## AGPL release obligations

- Keep [`LICENSE`](../LICENSE) unmodified.
- Declare `AGPL-3.0-only` consistently.
- Provide the complete Corresponding Source required for covered distributions.
- If a modified version is operated for remote network users, provide the
  source offer required by AGPL section 13.
- Preserve applicable notices and identify third-party material and licenses.
- Confirm the publisher owns or can license every original contribution.
- Do not claim that AGPL forces a pull request to the original repository.

See [`CONTRIBUTING.md`](../CONTRIBUTING.md) for the contribution workflow. This
summary is operational guidance, not legal advice.

## Release checklist

- [ ] Clean destination contains only manifest paths.
- [ ] Full unit, contract, offline, and replay gates pass.
- [ ] README map and manifest are identical.
- [ ] Documentation covers architecture, setup, operation, integration,
      deployment, testing, troubleshooting, security, contribution, and
      release.
- [ ] Current implementation limits are visible.
- [ ] External claims have canonical sources.
- [ ] No secrets or source-environment fingerprints are present.
- [ ] License and corresponding-source plan are reviewed.
- [ ] Staged diff is read completely.
- [ ] Owner approved the exact commit and push.
- [ ] Hosted archive was independently verified.

## Versioning future releases

For each release:

1. summarize contract, router, adapter, evaluation, and documentation changes;
2. call out incompatible contract or policy behavior;
3. record verification commands and results;
4. preserve old evidence under its original contract version;
5. requalify vendor behavior that may have changed;
6. refresh dated prices and capabilities from official sources;
7. publish only after the same clean-copy review.
