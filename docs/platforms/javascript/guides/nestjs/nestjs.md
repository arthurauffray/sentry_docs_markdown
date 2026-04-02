# Nest.js


Learn how to set up Sentry in your Nest.js app and capture your first errors.


<!-- Platform-specific content: getting-started-prerequisites -->


## Step 1: Install

### Install the Sentry SDK

Run the command for your preferred package manager to add the Sentry SDK to your application:

<!-- Platform-specific content: getting-started-install -->


## Step 2: Configure

Choose the features you want to configure, and this guide will show you how:


**Want to learn more about these features?**


### Initialize the Sentry SDK

To import and initialize Sentry, create a file named `instrument.ts` in the root directory of your project and add the following code:

<!-- Platform-specific content: getting-started-config -->


### Apply Instrumentation to Your App

Make sure to import the `instrument.ts` file before any other modules:

```typescript {1-2}
// Import this first!

// Now import other modules


async function bootstrap() {
  const app = await NestFactory.create(AppModule);
  await app.listen(3000);
}

bootstrap();
```

Afterward, add the `SentryModule` as a root module to your main module:

```typescript {2, 8}


@Module({
  imports: [
    SentryModule.forRoot(),
    // ...other modules
  ],
  controllers: [AppController],
  providers: [AppService],
})
export class AppModule {}
```

## Step 3: Capture Nest.js Errors

<!-- Platform-specific content: getting-started-capture-errors -->


## Step 4: Isolate Async Context for Background Jobs (Optional)

If your NestJS app uses background jobs (such as `@Cron()`, `@Interval()`, `@OnEvent()`, or BullMQ), breadcrumbs from those jobs can leak into unrelated HTTP request error events. Wrap your background job handlers with `Sentry.withIsolationScope()` to isolate them. See [Isolate Background Job Scopes](/features/async-context) for details and code examples.

## Step 5: Add Readable Stack Traces With Source Maps (Optional)

The stack traces in your Sentry errors probably won't look like your actual code. To fix this, upload your source maps to Sentry.
The easiest way to do this is by using the Sentry Wizard:

```bash
npx @sentry/wizard@latest -i sourcemaps
```

## Step 6: Verify Your Setup

Let's test your setup and confirm that Sentry is working correctly and sending data to your Sentry project.

<!-- Platform-specific content: getting-started-verify -->


### View Captured Data in Sentry

Now, head over to your project on [Sentry.io](https://sentry.io/) to view the collected data (it takes a couple of moments for the data to appear).


**Need help locating the captured errors in your Sentry project?**


## Next Steps

At this point, you should have integrated Sentry into your Nest.js application and should already be sending data to your Sentry project.

Now's a good time to customize your setup and look into more advanced topics.
Our next recommended steps for you are:

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
- Extend Sentry to your frontend using one of our [frontend SDKs](/)
- Learn how to [manually capture errors](/platforms/javascript/guides/nestjs/usage/)
- Continue to [customize your configuration](/platforms/javascript/guides/nestjs/configuration/)
- Get familiar with [Sentry's product features](/product) like tracing, insights, and alerts


- Check out alternative [installation methods](/install)
- Find various topics in [Troubleshooting](/troubleshooting)
- [Get support](https://sentry.zendesk.com/hc/en-us/)
