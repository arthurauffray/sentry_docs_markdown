# Set Up User Feedback


Learn how to enable User Feedback in your app.


The User Feedback feature allows you to collect user feedback from anywhere inside your application at any time, without needing an error event to occur first.

Note that if you're using a self-hosted Sentry instance, you'll need to be on version 24.4.2 or higher in order to use the full functionality of the User Feedback feature. Lower versions may have limited functionality.

|User Feedback iOS              |User Feedback Android                     |
|:-----------------------------:|:---------------------------------------: |
|<!-- Image: User Feedback Widget on React Native iOS =500x -->  |<!-- Image: User Feedback Widget on React Native Android =500x --> |

## User Feedback Widget

The user feedback widget allows users to submit feedback from anywhere inside your application.

To collect user feedback from inside your application use the `showFeedbackWidget` method.

```javascript

Sentry.wrap(RootComponent);

Sentry.showFeedbackWidget();
```

You may also use the `showFeedbackButton` and `hideFeedbackButton` to show and hide a button that opens the Feedback Widget.

```javascript

Sentry.wrap(RootComponent);

Sentry.showFeedbackButton();
Sentry.hideFeedbackButton();
```

Note that [the root application component must be wrapped with `Sentry.wrap`](/platforms/react-native/#wrap-your-app) for the `showFeedbackWidget` and `showFeedbackButton` methods to work. The methods depend on the React Native `Modal` implementation. It is supported fully in the legacy architecture. For the new architecture (Fabric renderer) it requires React Native `0.71` and up.

To configure the widget or the button you can use the `Sentry.feedbackIntegration({})` or add it to your Sentry initialization.

```javascript

Sentry.init({
  dsn: "YOUR_DSN_HERE",

  integrations: [
    Sentry.feedbackIntegration({
        // Additional SDK configuration goes in here, for example:
        styles:{
            submitButton: {
                backgroundColor: '#6a1b9a',
            },
        },
        namePlaceholder: 'Fullname',
    }),
  ],
});
```

There are many options you can pass to the integration constructor. See the [configuration documentation](/platforms/react-native/user-feedback/configuration/) for more details.

### Shake to Report

You can enable shake-to-report so that shaking the device opens the Feedback Widget. Enable it declaratively via the `feedbackIntegration` option:

```javascript
Sentry.feedbackIntegration({
  enableShakeToReport: true,
});
```

Or control it programmatically:

```javascript
// Start listening for shake gestures to open the feedback widget
Sentry.enableFeedbackOnShake();

// Stop listening for shake gestures
Sentry.disableFeedbackOnShake();
```

### Feedback Widget Component

You can also integrate the `FeedbackWidget` component manually in your app.

```javascript

<FeedbackWidget/>
```

For the full set of options you can pass to the `FeedbackWidget` component see the [configuration documentation](/platforms/react-native/user-feedback/configuration/).

> **Note:** Note that when the device is offline, the feedback will be stored locally and sent when the device is back online.

### Session Replay

The User Feedback widget integrates seamlessly with Session Replay. When the widget is opened, the SDK buffers up to 30 seconds of the user's session. If feedback is submitted, this replay is sent along with the feedback, allowing you to view both the feedback and the user's actions leading up to the feedback submission.

## User Feedback API

The user feedback API allows you to collect user feedback while utilizing your own UI. You can use the same programming language you have in your app to send user feedback. In this case, the SDK creates the HTTP request so you don't have to deal with posting data via HTTP.

Sentry pairs the feedback with the original event, giving you additional insight into issues. Sentry needs the `eventId` to be able to associate the user feedback to the corresponding event. For example, to get the `eventId`, you can use [`before-send`](/configuration/options/#before-send) or the return value of the method capturing an event.

<!-- Platform-specific content: user-feedback/sdk-api-example/ -->
