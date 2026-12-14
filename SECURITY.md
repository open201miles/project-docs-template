# Security Policy

## Supported Versions

Security fixes are actively applied to the current `main` branch.

| Version | Supported | Security Policy |
|---|---|---|
| `0.1.x` (`main`) | :white_check_mark: | Best-effort maintenance; security fixes prioritised, no guaranteed response time |
| `< 0.1.0` | :x: | Unsupported |

## Reporting a Vulnerability

If you discover a potential security vulnerability, please report it responsibly:

1. **GitHub Private Security Advisory (Preferred):** [Submit an Advisory](https://github.com/open201miles/project-docs-template/security/advisories/new)
2. **Detail-free fallback:** **Fallback if the link above shows no reporting form** (private reporting is not enabled for this repository): open a [detail-free security contact request](https://github.com/open201miles/project-docs-template/issues/new?title=Security%20contact%20request) that contains only the words "Security contact request" - no vulnerability details, logs, paths or data. A maintainer will then arrange a private channel.
3. There is currently no monitored security mailbox; please do not report by e-mail and never put vulnerability details into a public issue.

Please include the affected profile (`MINIMAL`, `STANDARD`, `FULL`), reproduction steps, expected impact, and a minimal sanitized example. Reports are handled with high priority. Coordinated disclosure is requested until a patch is released.

## Security Architecture & Invariants

- **Local-First & Zero-Egress**: The template generation tool (`init-project`) and maintenance scripts (`doc-lint`, `todo-archive`, `workflows-sync`) operate entirely on local disk. Zero outbound telemetry, network calls, or egress traffic occur during template instantiation or upgrading.
- **Deterministic Staging Isolation**: Template generation stages files in a temporary sidecar directory beside the target. Output files are promoted atomically only after link validation and placeholder verification pass. Existing non-empty targets are protected from accidental destruction.
- **SHA-256 Manifest Integrity & Fail-Closed Upgrades**: Upgrades verify `.project-docs-template.json` checksums against disk state. If any managed file has been modified by the user or an unowned file collision occurs, the upgrade operation fails closed and aborts without modifying target files.
- **Non-Elevation & User-Mode Safety**: All scripts execute in standard user context without requiring administrative or root elevation.

---

# Sicherheitsrichtlinie (Deutsche Fassung)

## Unterstützte Versionen

Sicherheitsupdates werden auf dem aktuellen `main`-Branch bereitgestellt.

| Version | Unterstützt | Status |
|---|---|---|
| `0.1.x` (`main`) | :white_check_mark: | Pflege nach bestem Bemühen; Sicherheitskorrekturen vorrangig, keine zugesicherte Reaktionszeit |
| `< 0.1.0` | :x: | Nicht unterstützt |

## Sicherheitslücken melden

Bitte melden Sie Sicherheitslücken diskret und verantwortungsvoll:

1. **GitHub Private Security Advisory (Bevorzugt):** [Sicherheitsbericht einreichen](https://github.com/open201miles/project-docs-template/security/advisories/new)
2. **Detailfreier Ausweichweg:** **Ausweichweg, falls der Link oben kein Meldeformular zeigt** (private Meldungen sind für dieses Repository nicht aktiviert): eine [detailfreie Sicherheitskontakt-Anfrage](https://github.com/open201miles/project-docs-template/issues/new?title=Security%20contact%20request) eröffnen, die nur die Worte „Security contact request“ enthält - keine Schwachstellendetails, Logs, Pfade oder Daten. Ein Maintainer vereinbart dann einen vertraulichen Kanal.
3. Derzeit gibt es kein überwachtes Postfach für Sicherheitsmeldungen; bitte nicht per E-Mail melden und niemals Schwachstellendetails in ein öffentliches Issue schreiben.

Bitte nennen Sie das betroffene Profil (`MINIMAL`, `STANDARD`, `FULL`), Schritte zur Reproduktion sowie ein bereinigtes Minimalbeispiel. Bitte öffnen Sie keine öffentlichen GitHub-Issues mit Schwachstellendetails für ungepatchte Schwachstellen.

## Sicherheits- und Architektur-Invarianten

- **Local-First- & Zero-Egress-Architektur**: Die Vorlagengenerierung (`init-project`) sowie alle Begleitwerkzeuge (`doc-lint`, `todo-archive`, `workflows-sync`) laufen vollständig lokal und offline ab. Es werden keinerlei Telemetrie- oder Netzwerkverbindungen aufgebaut.
- **Deterministische Staging-Isolation**: Vorlagendateien werden zuerst in einem isolierten Staging-Ordner neben dem Zielverzeichnis aufgebaut und auf Integrität geprüft. Ein bestehendes, nicht-leeres Zielverzeichnis wird niemals versehentlich überschrieben.
- **SHA-256-Manifest-Integrität & Fail-Closed-Upgrade**: Profil-Upgrades gleichen Prüfsummen in `.project-docs-template.json` bitgenau ab. Bei Benutzeranpassungen oder Dateikollisionen bricht der Prozess deterministisch ab (*Fail-Closed*), ohne das Zielverzeichnis zu beschädigen.
- **Standard-Benutzerkontext**: Alle Werkzeuge laufen ohne Administrator- oder Root-Rechte.

