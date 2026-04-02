# OpenTelemetry Agent Without Auto Init


Using OpenTelemetry with sentry-opentelemetry-agent and AUTO_INIT disabled.


You may also disable automatic initialization of Sentry in `sentry-opentelemetry-agent` by setting `SENTRY_AUTO_INIT=false` as an environment variable. Doing this will mean you'll either have to use another Sentry integration that performs initialization, (for example Spring Boot), or initialize Sentry manually.

<!-- Platform-specific content: performance/opentelemetry-setup/agent-auto-init-recommendation/disabled -->


## Install

<!-- Platform-specific content: performance/opentelemetry-install/with-java-agent/without-auto-init -->


## Usage

<!-- Platform-specific content: performance/opentelemetry-setup/with-java-agent/without-auto-init -->


## Debugging

<!-- Platform-specific content: performance/opentelemetry-setup/with-java-agent/without-auto-init/debugging -->


## Turn Off Exporter Error Messages

<!-- Platform-specific content: performance/opentelemetry-setup/with-java-agent/exporter-messages -->
