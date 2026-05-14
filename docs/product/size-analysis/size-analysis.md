# Size Analysis


Monitor mobile builds for size changes before they reach users.


Size Analysis monitors your mobile app size to prevent regressions before they reach users. Upload builds from CI to spot regressions early, understand what's inside each bundle, and keep release artifacts lean.

## Why Track App Size?

- Faster downloads reduce install drop-off
- Install size is linked to uninstall rates, particularly for customers with limited storage or slower connections
- Size bloat can have downstream technical impact: longer build times, startup times, code complexity, etc.

## Configuring Size Analysis Uploads

All Sentry accounts have an included 100 builds of Size Analysis per month. Below are mechanisms to control which builds are processed for Size Analysis.

### Uploading Select Builds

Control which builds get uploaded by configuring your CI workflow triggers. For example, upload when commits land on main or release branches:

```yml
on:
  push:
    branches:
      - main
      - release/*

jobs:
  build_and_upload:
    # ...
```

See [Integrating Into CI](/product/size-analysis/integrating-into-ci/) for end-to-end setup, and our sample GitHub actions for [Android](https://github.com/EmergeTools/hackernews/blob/main/.github/workflows/android_emerge_upload.yml) and [iOS](https://github.com/EmergeTools/hackernews/blob/main/.github/workflows/ios_emerge_upload_pr.yml). Platform-specific upload steps are covered in the [Upload Guides](#upload-guides) below.

## Features

### Build Details

Size Analysis breaks down your mobile app so you can see exactly where size is coming from. It surfaces Insights that recommend concrete fixes, such as compressing images or stripping debug info.

<!-- Image: Build details screenshot placeholder -->

Size Analysis also provides actionable insights on how you can reduce your app's size. Insights are tailored to each platform. Dive deeper in:

<!-- Image: Build details screenshot placeholder =600x -->

- [Android](/platforms/android/size-analysis/insights/)
- [iOS](/platforms/apple/guides/ios/size-analysis/insights/)
- [React Native](/platforms/react-native/size-analysis/insights/)
- [Flutter](/platforms/dart/guides/flutter/size-analysis/insights/)

### Build Comparison

Compare any two builds to see what changed, review module-level diffs, and confirm that optimizations worked. Build comparisons are automatically generated when [uploading as part of CI](/product/size-analysis/integrating-into-ci/), but can also be manually triggered for any two builds.

#### Insight Diff

The Insight diff shows the changes in insights between the two builds. This diff will show if a new insight is present in the build or if an insight as been addressed.

<!-- Image: Build comparison - Insight Diff -->

#### Table Diff

The table diff shows every file change between the two builds. This diff will show if the file was added, removed, or changed. By default, the table hides changes under 500 B, but you can toggle this directly in the table.
<!-- Image: Build comparison - Table Diff -->

#### X-Ray Diff

The X-Ray diff shows a visual representation of the file changes between the two builds. This diff will show if the file was added, removed, or changed.

<!-- Image: Build comparison - X-ray Diff -->

### Status Checks

Integrate into CI Size Analysis results on pull requests. You can track size on every commit to ensure there are no unnecessary size increases. You can configure rules to automatically fail checks when thresholds are exceeded.

<!-- Image: Status check screenshot placeholder -->

Learn how to set it up in the [CI integration guide](/product/size-analysis/integrating-into-ci/).

### Monitoring and Alerting

To get a Slack alert (or other notifications) when a build crosses a size threshold, use [Mobile Builds Monitors](/product/monitors-and-alerts/monitors/#mobile-builds-monitor-settings). Monitors complement [Status Checks](#status-checks) by alerting on cadenced uploads, not just PRs.

Common workflows:

- **Nightly builds** — alert when last night's build grew more than 2% vs. the prior night
- **Weekly release branch** — alert when the release candidate exceeds an absolute size limit (e.g. 200 MB Download Size)

## Finding Uploaded Builds

You can find uploaded builds through the Releases page. Builds will show up in two places:

1. When a Mobile Project is selected on the Releases page, you will see a "Mobile Builds" tab. This tab will list all the builds for the project.

   <!-- Image: Mobile Builds tab screenshot -->

2. Mobile Builds will show up in a single Release's details page. Here you will see every build for the Release's version.

   <!-- Image: Mobile Builds in Release details page screenshot -->

## Upload Guides

You can follow the platform guides to learn how to upload builds for Size Analysis:

- [Android](/platforms/android/size-analysis/)
- [iOS](/platforms/apple/guides/ios/size-analysis/)
- [React Native](/platforms/react-native/size-analysis/)
- [Flutter](/platforms/dart/guides/flutter/size-analysis/)

### Upload Metadata

Below is the metadata included in your build, regardless of the platform.

We use build metadata to organize builds in the UI and ensure correct comparisons.

| Field                   | Description                                                                                               |
| ----------------------- | --------------------------------------------------------------------------------------------------------- |
| `org`\*                 | Sentry organization slug                                                                                  |
| `project`\*             | Sentry project slug                                                                                       |
| `build-configuration`\* | Build configuration describing how the app was built, for example `Release` or `Debug` or `Release-Bazel` |
| `head-sha`              | Current commit SHA                                                                                        |
| `base-sha`              | Base commit SHA (for comparisons, recommended to use the branch's merge-base)                             |
| `vcs-provider`          | VCS provider name (for example `github`, `gitlab`, `bitbucket`, `azure`, `github_enterprise`). If not provided, the provider will be auto-detected from the git remote URL. Note: Only `github` and `github_enterprise` are supported for status checks. |
| `head-repo-name`        | Repository name (`org/repo`)                                                                              |
| `pr-number`             | Pull request number                                                                                       |
| `head-ref`              | Branch or tag name                                                                                        |
| `base-ref`              | Base branch name                                                                                          |
| `install-group`         | [Install group(s)](/product/build-distribution/#install-groups) to control update visibility between builds. Can be specified multiple times |

\* _required field_


### Configuring Processing Filters in Sentry Settings

You can further tune your builds for Size Analysis in Sentry Settings. Go to your project's [Mobile Builds](https://sentry.io/orgredirect/organizations/:orgslug/settings/projects/:projectId/mobile-builds/) settings.

<!-- Image: Mobile Builds Settings Page -->

By default, Size Analysis processes all uploaded builds. You can configure filters to only process builds for specific criteria, e.g. `git_head_ref: main`, `build_configuration_name: Release`, etc. Below is an example filter for a specific bundle (`com.emergetools.hackernews`) and branch (`main`).

<!-- Image: Example Filter for specific bundle + branch -->

## Using Webhooks

You can use webhooks to be notified when a new build is uploaded for Size Analysis. To enable, you can follow these [docs](/integrations/integration-platform/webhooks/preprod-artifacts/).
