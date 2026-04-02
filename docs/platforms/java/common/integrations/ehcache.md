# Ehcache Integration


Learn how to trace Ehcache cache operations with Sentry.


Sentry can trace cache operations performed by [Ehcache](https://www.ehcache.org/), a widely-used Java caching library. Cache spans appear in Sentry's [Caches dashboard](https://sentry.io/orgredirect/organizations/:orgslug/insights/backend/caches/).


## Spring Boot

If you're using Ehcache as your Spring Boot cache provider, cache tracing is built into the Sentry Spring Boot starter. Enable it in your configuration:

```properties
sentry.enable-cache-tracing=true
sentry.traces-sample-rate=1.0
```

```yaml
sentry:
  enable-cache-tracing: true
  traces-sample-rate: 1.0
```

All `@Cacheable`, `@CachePut`, and `@CacheEvict` operations will automatically produce Sentry spans — no additional dependencies or code changes required.

See [`enableCacheTracing`](/configuration/options/#enableCacheTracing) for more details on this option.


## Plain Java

Ehcache 3 implements the [JCache (JSR-107)](https://www.ehcache.org/documentation/3.0/107.html) API natively. Use it together with the [Sentry JCache integration](/integrations/jcache/) to trace cache operations.
