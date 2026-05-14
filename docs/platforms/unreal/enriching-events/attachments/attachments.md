# Attachments


Learn more about how Sentry can store additional files in the same request as event attachments.


Sentry can enrich your events for further investigation by storing additional files, such as config or log files, as attachments.

## Creating Attachments

The simplest way to create an attachment is to use a `path`. The SDK will read the contents of the file each time it prepares an event or transaction, then adds the attachment to the same [envelope](https://develop.sentry.dev/sdk/data-model/envelopes/). If the SDK can't read the file, the SDK logs an error message and drops the attachment.

```cpp
#include "SentryAttachment.h"

const FString& Path = "your/path/file.log";
const FString& Filename = "file.log";

USentryAttachment* Attachment = NewObject();
Attachment->InitializeWithPath(Path, Filename);
```

The same result can be achieved by calling the `CreateSentryAttachmentWithPath` function in blueprint.

Alternately, use `bytes` to initialize an attachment. When doing so, you also need to specify a filename.

```cpp
#include "SentryAttachment.h"

const TArray<uint8>& Data = ...

const FString& Filename = "file.log";

USentryAttachment* Attachment = NewObject();
Attachment->InitializeWithData(Data, Filename);
```

The same result can be achieved by calling the `CreateSentryAttachmentWithData` function in blueprint.

If your SDK supports offline caching, which is typical for mobile, each attachment is stored to disk for each event or transaction you capture when the device is offline. When using large attachments, this storage can consume the disk space if the device is offline for a longer time period. You can specify [maximum attachment size](#maximum-attachment-size) to drop large attachments and avoid this issue.

In addition, you can set these parameters:

`filename`

The filename is the name of the file to display in Sentry. When using bytes you have to specify a filename, whereas with a path you don't as the SDK is going to use the last path component.

`contentType`

The type of content stored in this attachment. Any [MIME type](https://www.iana.org/assignments/media-types/media-types.xhtml) may be used; the default is `application/octet-stream`.

`mimetype`

The specific media content type that determines how the attachment is rendered in the Sentry UI. We currently support and can render the following MIME types:

- `text/plain`
- `text/css`
- `text/csv`
- `text/html`
- `text/javascript`
- `text/json` or `text/x-json` or `application/json` or `application/ld+json`
- `image/jpeg`
- `image/png`
- `image/gif`
- `image/webp`
- `image/avif`
- `video/webm`
- `video/mp4`

## Uploading Attachments

Attachments live on the [Scope](/enriching-events/scopes/). You can either add an attachment on the global scope to be sent with every event or add it on the [local Scope](/enriching-events/scopes/#local-scopes) to just send the attachment with one specific event.

```cpp
USentrySubsystem* SentrySubsystem = GEngine->GetEngineSubsystem();

USentryAttachment* Attachment = NewObject();
Attachment->InitializeWithPath("your/path/file.log", "file.log");

SentrySubsystem->AddAttachment(Attachment);
```

The same result can be achieved by calling the corresponding function in blueprint:

<!-- Image: Upload attachmnet -->

> **Note:** Sentry allows at most 40MB for a compressed request, and at most 200MB of uncompressed attachments per event, including the crash report file (if applicable). Uploads exceeding this size are rejected with HTTP error `413 Payload Too Large` and the data is dropped immediately. To send files that exceed these limits, enable [Large Attachments](#large-attachments) on supported platforms.

Attachments are retained for 30 or 90 days, based on [your plan's data retention period](/security-legal-pii/security/data-retention-periods/#default-data-retention-by-plan); if your total storage included in your quota is exceeded, attachments will not be stored. You can delete attachments or their containing events at any time. Deleting an attachment does not affect your quota - Sentry counts an attachment toward your quota as soon as it is stored.

Learn more about how attachments impact your [quota](/pricing/quotas/).

### Access to Attachments

To limit access to attachments, navigate to your organization's **General Settings**, then select the _Attachments Access_ dropdown to set appropriate access — any member of your organization, the organization billing owner, member, admin, manager, or owner.

<!-- Image: Attachments Access -->


By default, access is granted to all members when storage is enabled. If a member does not have access to the project, the ability to download an attachment is not available; the button will be greyed out in Sentry. The member may only view that an attachment is stored.

## Store Minidumps as Attachments

[Minidumps](/platforms/native/guides/minidumps/#what-is-a-minidump) may contain sensitive information about the target system, such as environment variables, local pathnames, or in-memory representations of input fields, including passwords. By default, Sentry only uses minidump files to create events and immediately drops them. All sensitive information is stripped from the resulting events.

All attachment types, including log files, screenshots and minidumps (if you enable Store Minidumps As Attachments),
are retained for 30 or 90 days, based on [your plan's data retention period](/security-legal-pii/security/data-retention-periods/#default-data-retention-by-plan) when sent to Sentry. Note that Sentry does not apply data scrubbing to attachments.


> **Note:** ☝ This feature is supported on Windows, Linux, and Android.

### Enabling Minidump Storage

You can enable _Store Minidumps As Attachments_ in your organization or project settings under **Security & Privacy**. By default, this setting is disabled. Determine the maximum number of crash reports that will be stored per issue; disabled, unlimited, or maximum per issue:

<!-- Image: Store Minidumps as Attachments Configuration Example -->


If you set a limit per issue, as in the example above, a limit of 5, Sentry will store the first 5 attachments associated with this issue, but drop any that follow. To make room for additional attachments, delete them. Sentry will then accept attachments until the limit is reached again.


## Viewing Attachments

Attachments display on the bottom of the **Issue Details** page for the event that is shown.

<!-- Image: Attachments Access Denied -->


Alternately, attachments also appear in the _Attachments_ tab on the **Issue Details** page, where you can view the _Type_ of attachment, as well as associated events. Click the Event ID to open the **Issue Details** of that specific event.

<!-- Image: Attachments List Example -->


## Maximum Attachment Size

The scale is bytes and the default is `20 MiB`. Please also check the
[maximum attachment size of Relay](/product/relay/options/)
to make sure your attachments don't get discarded there.

## Large Attachments

By default, all attachments are embedded inline in the event envelope, so they're subject to the [size limits](#uploading-attachments) above. To send larger files, enable the `EnableLargeAttachments` option in plugin settings — when enabled, attachments above an internal size threshold are uploaded out-of-band via a separate request and referenced from the envelope by location.

> **Note:** Currently supported on Windows, Linux, Mac (with native backend) and consoles.
