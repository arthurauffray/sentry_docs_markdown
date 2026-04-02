# 🛡️ Sentry Docs Markdown

> **Mirroring the Sentry Documentation in clean, structured Markdown.**

An offline-first, LLM-optimized collection of the entire Sentry documentation. Every SDK, every product feature, and every guide — organized and ready for your next project.

---
#### Note: read [structure.md](/structure.md) to understand definitions and available categories.
----

## ✨ Features

- 🏎️ **Optimized for LLMs**: Perfectly formatted for RAG (Retrieval Augmented Generation) and AI context. All JSX/MDX components have been converted to clean markdown.
- 📂 **Structured Layout**: Mirrors the official [Sentry Documentation](https://docs.sentry.io/).
- 💻 **Multi-Platform**: Comprehensive SDK docs for Python, JavaScript, Go, Java, Ruby, PHP, .NET, React Native, Flutter, and 15+ more platforms.
- 🔍 **Searchable**: Grep your way through the entire Sentry ecosystem in milliseconds.
- 📄 **Clean Markdown**: Zero JSX, zero MDX components, just the docs.

## 📁 Repository Structure

The documentation is organized by main categories:

```text
docs/
├── account/                    # Account management & auth tokens
├── ai/                         # AI features, agents, MCP
├── api/                        # REST API reference & guides
├── cli/                        # Sentry CLI usage
├── concepts/                   # Core concepts (data management, search, OTLP)
├── contributing/               # Contributing to the docs
├── guides/                     # Integration & migration guides
├── organization/               # Org settings, SSO, integrations (50+)
├── platforms/                  # SDK docs (20+ platforms)
│   ├── python/                 # Python SDK
│   ├── javascript/             # JavaScript SDK (Node, React, Vue, etc.)
│   ├── go/                     # Go SDK
│   ├── java/                   # Java SDK (Spring, Android)
│   ├── dotnet/                 # .NET SDK
│   ├── ruby/                   # Ruby SDK
│   ├── php/                    # PHP SDK (Laravel, Symfony)
│   ├── react-native/           # React Native SDK
│   └── ... and 15+ more
├── pricing/                    # Pricing, quotas, spike protection
├── product/                    # Product features
│   ├── alerts/                 # Alert rules & notifications
│   ├── issues/                 # Issue tracking & triage
│   ├── dashboards/             # Custom dashboards
│   ├── explore/                # Discover, profiling, session replay
│   ├── insights/               # Performance insights
│   ├── releases/               # Release management
│   └── ... and more
└── security-legal-pii/         # Security, privacy, data scrubbing
```

## 🚀 Getting Started

Simply clone the repo and start reading. If you're using this with an AI assistant, point it towards specific files for instant context:

```bash
# Example: Find all Python SDK configuration docs
grep -rn "sentry_sdk.init" docs/platforms/python/

# Example: Learn about issue alerts
cat docs/product/alerts/alerts.md

# Example: Find API authentication docs
cat docs/api/auth.md
```

## 🛠️ Built for Developers

Whether you're setting up error monitoring, debugging a production issue, or integrating Sentry into a CI/CD pipeline, having the docs at your fingertips (without the browser overhead) is a game changer.

- **Fast**: No loading states, just text.
- **Offline**: Works in the air, on a train, or in a bunker.
- **Accurate**: Transformed directly from the official Sentry docs repo.

## 🔧 Tools

### Platform Filter

Use `filter_docs.py` to create a copy of the docs with only content relevant to a specific platform:

```bash
python filter_docs.py --source docs --destination docs_python --platform python
```

---

*Note: This repository is a community-maintained mirror and is not affiliated with Sentry (Functional Software, Inc.).*
