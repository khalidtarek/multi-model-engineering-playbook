# Contributing

Thank you for improving the Multi-Model Engineering Playbook.

## Reciprocity

This repository is licensed under the GNU Affero General Public License,
version 3 only (`AGPL-3.0-only`). If you distribute a modified version, you
must satisfy the AGPL's corresponding-source obligations. If you modify the
software and let users interact with it remotely over a network, section 13
requires those users to be offered the Corresponding Source of that running
version at no charge.

The AGPL requires source availability in those circumstances; it does not
require a pull request to this original repository. Upstream contributions are
strongly encouraged because a shared implementation, test, adapter correction,
or evaluation scenario benefits the whole community.

This summary is not a substitute for the complete [`LICENSE`](LICENSE).

## Contribution workflow

1. Open an issue describing the problem, evidence, and proposed scope.
2. Keep vendor behavior qualified and link material claims to official sources.
3. Add or update deterministic tests and realistic evaluation scenarios.
4. Run:

   ```text
   python3 -m unittest discover -s tests -p "test_*.py"
   python3 -m delegation_manager validate --all-public-templates
   python3 -m delegation_manager eval run --suite offline
   python3 -m delegation_manager eval run --suite replay
   ```

5. Submit a focused pull request with the exact proof output, limitations, and
   any licensing or source-attribution implications.

## Contribution terms

By submitting a contribution, you agree to license it under
`AGPL-3.0-only`. You represent that you have the right to submit it and that
third-party material is identified with its applicable license and source.

Do not submit credentials, private paths, proprietary prompts, transcripts,
customer data, hidden reasoning, or third-party code without redistribution
rights.

No contributor may remove the permanent human approval gates, replace
independent proof with model self-report, or describe simulated evaluation as
live vendor evidence.
