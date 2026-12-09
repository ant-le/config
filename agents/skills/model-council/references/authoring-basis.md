# Expert council preferences and authoring basis

The [configuration](../profiles/default.json) version 6 keeps the version 5 model
identities, requested high reasoning and review weights. It replaces native
provider instance IDs and launch-option keys with portable preferences; it does
not change the selected models, effort or weights. No separate budget profile is
selected automatically.

The configured Google, Anthropic, OpenAI and Muse seats have review weights of
0.15, 0.30, 0.30 and 0.25 respectively. These are user preferences, not measured
accuracy or correctness probabilities. [Weighting rules](weighting.md) govern
aggregation and its limits. Similarly named reasoning controls do not establish
equal compute across providers.

Resolve model identities and the requested reasoning level against the actual
harness's supported native controls. Keep the mapping and provider installation
settings local. Missing support must be reported before the stage; do not silently
substitute another setting, model or orchestrator. Run-only overrides do not edit
the profile. Persisted preference changes increment its version.

## Authoring and evidence

Keep skill discovery narrow, disclose references progressively and specify
outcomes and access boundaries without prescribing private reasoning. Native
formats govern discovery; verify actual loading on each installed harness.
`model-council` can be installed alone; `improve` depends on it. Machine setup and
provider authentication are separate from portable instruction validation.

The workflow borrows failure-informed revision from
[GEPA](https://arxiv.org/abs/2507.19457), independent diverse judgments from
[PoLL](https://arxiv.org/abs/2404.18796), bias precautions from
[MT-Bench](https://arxiv.org/abs/2306.05685), and outcome/trace separation from
[Anthropic's evaluation guide](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).
These sources do not validate this profile or establish local productivity gains.
