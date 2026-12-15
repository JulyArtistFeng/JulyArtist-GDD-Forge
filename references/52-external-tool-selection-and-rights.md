# 52 · External Tool Selection and Third-Party Rights

## Purpose and boundary

This guide governs optional external libraries, frameworks, editors, services, models, asset packs and data sources. It is a decision policy, not a curated catalogue or a declaration that any external product is part of GDD-Forge. The default is to use the project's existing capabilities and add no dependency unless a demonstrated need justifies it.

A recommendation is not approval to install, purchase, connect an account, upload project data, change a pinned tool or modify the production stack.

## Selection workflow

1. **Define the gap.** State the capability the project lacks, the smallest task that demonstrates the gap, the acceptance condition and what the current stack can already do. Compare an external option with direct implementation and the existing incumbent.
2. **Verify the candidate.** Use first-party documentation and the exact repository, product, release or package that would be used. Record the version or revision, maintenance evidence, supported platforms, dependencies, security posture, data handling, export path and known limitations. A popularity metric or a repository description is not proof of suitability.
3. **Apply hard constraints first.** Reject candidates that conflict with the approved stack, platform, budget, privacy, security, accessibility, distribution or licensing requirements. Do not average away a hard constraint with convenience.
4. **Compare a bounded task.** Where a comparison is justified, use the same public or synthetic input and the same success criteria. Compare output quality, reliability, setup effort, integration work, migration cost, ongoing maintenance, failure recovery and portability. Separate verified facts from assumptions and observed results.
5. **Make a reversible decision.** Choose only when the expected gain is material and the integration cost is understood. Keep a working fallback until the candidate has passed a project-specific trial. Record why the option was selected, deferred or rejected, and the condition that would reopen the decision.
6. **Re-check before release.** Revisit version, license, dependencies, platform support and security when the selected version changes or the project approaches distribution.

Use these decision labels consistently:

- **USE** — approved for the stated project scope and version.
- **OPTIONAL** — potentially useful, but not required or installed.
- **STUDY_ONLY** — information may inform an original design; no source, asset or dependency reuse is authorized.
- **REJECT** — fails a hard constraint or offers insufficient benefit for its cost.

If browsing or source access is unavailable, mark current status **unverified**. Do not invent current activity, license terms, compatibility or maintenance claims. Give the exact checks needed before a decision can be made.

## Rights and reuse boundaries

Evaluate each kind of material independently:

- Software source code and compiled packages.
- Art, animation, fonts, UI, audio, music and other media.
- Characters, settings, maps, dialogue, stories and other expressive content.
- Model weights, datasets, training material, generated outputs and hosted services.
- Trademarks, logos, attribution requirements and bundled third-party components.

A software license does not automatically cover bundled media, fonts, models, datasets, trademarks or external services. A package's main license does not prove that every dependency or sample asset has the same terms. Public visibility, downloadability, decompilation or an absent license notice is not permission for commercial copying or redistribution.

Prefer original implementation and original content when rights are unclear. Do not copy third-party code or expressive assets unless the exact material and intended use are explicitly authorized. Keep required notices and attribution with any approved reuse.

## Decision record

For any non-trivial external selection, record:

- Capability gap and acceptance test.
- Candidate name and exact version/revision.
- First-party source and date checked.
- License and separately licensed components.
- Compatibility, security, privacy and platform findings.
- Setup, integration, migration and maintenance costs.
- Trial method, observed result and unresolved unknowns.
- Decision label, owner/approval and rollback path.

For routine design work, do not perform external research merely because this guide exists. Load it only when an external dependency, service, asset source or reuse question materially affects the project.
