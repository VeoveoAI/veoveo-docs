# veoveo-docs

Documents that span the repositories of the `VeoveoAI` organization. Each component
repository keeps the design of its own code in its `DESIGN.md`; this repository keeps
what no single component owns, the plan, its status and what was learned. Start with
the architecture.

| Document | Contents |
|---|---|
| [Architecture](ARCHITECTURE.md) | The platform's purpose, its components and their responsibilities, identities and trust boundaries, how a request is authorized, the Computer → Lore → factory → Hub workflow, configuration ownership, and the map of which `DESIGN.md` owns each topic |
| [Actors and work](ARCHITECTURE.md#actors-and-work) | How to follow work from a person to a Task, identify the participants and find the evidence for an action or charge. |
| [App URLs and public routing](ARCHITECTURE.md#app-urls-and-public-routing) | Which link to share, when the browser changes origin, and how Computer programs, file previews and provider callbacks reach their owners |
| [Feature review](AGENTS.md#feature-review) | How to check ownership before design and [test every feature](QUALIFICATION_CHECKLIST.md#checks-for-every-feature) |
| [Plan](PLAN.md) | What is next and what is open |
| [Ontology proposal](ONTOLOGY.md) | Shared definitions, observed and learned knowledge, open formats, relationships, executable semantics and the simulation evidence cycle |
| [Qualification Checklist](QUALIFICATION_CHECKLIST.md) | Every feature to test on the installation, for people and agents: how to check it, what proves it and its current status |
| [Learnings](LEARNINGS.md) | What holds and what not to repeat, learned while building the platform |
| [Platform Visual Guide](diagrams/veoveo-platform.html) | Three interactive views (platform, credential path and integration) in the whitepaper palette, with the snapshot date of the state they show. Open the HTML locally in a browser |

Design is written in its owner's `DESIGN.md`, or in the architecture when no
repository owns it, in the same change as the code. Status is the plan and the
checklist. Learnings are lessons, not history. Contributor instructions are in
[AGENTS.md](AGENTS.md).

## License

Apache-2.0. See [LICENSE](LICENSE).
