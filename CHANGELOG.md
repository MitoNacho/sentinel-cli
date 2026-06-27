# Changelog

All notable changes to this project will be documented in this file.

---

## [0.1.2] - 2026-06-28

### Added

- Professional startup banner using Rich.
- Automatic version display in the banner.
- Project branding shown before command execution.
- Banner automatically hidden when using `--json` to preserve machine-readable output.

### Improved

- Enhanced command-line user experience.
- Consistent visual identity across the application.
- Cleaner presentation for interactive terminal sessions.

### Changed

- Banner title now displays the current application version dynamically.
- Banner author information updated to "Created by Nacho Naves".

---

## [0.1.1] - 2026-06-27

### Added

- Automatic configuration loading from `.env`.
- `.env.example` template.
- Support for `python-dotenv`.

### Improved

- Simplified local development configuration.

---

## [0.1.0] - 2026-06-26

### Added

- Initial public release.
- Modular CLI architecture.
- AbuseIPDB integration.
- AlienVault OTX integration.
- VirusTotal integration.
- Risk Engine.
- Rich terminal formatter.
- JSON output.
- ThreadPoolExecutor service execution.
- Automatic service discovery.
- `--strict` mode.
- `--output` support.
