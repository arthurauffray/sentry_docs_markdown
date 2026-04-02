# AWS Lambda


Learn about using Sentry with AWS Lambda.


You can instrument your AWS Lambda functions in several different ways:

- **Without touching your code:**
    This method can be instrumented from the Sentry product by those who have access to the AWS infrastructure and doesn't require that you make any direct updates to the code. See the [AWS Lambda guide](/organization/integrations/cloud-monitoring/aws-lambda/).
- **By adding the Sentry Lambda Layer to your function manually:**
    While this is a quick way to add Sentry to your AWS Lambda function, it gives you limited configuration possibilities with environment vars. See [AWS Lambda Layer](/integrations/aws-lambda/manual-layer/).
- **By manually adding Sentry to your function code:**
    This method requires that you install the Sentry SDK into your AWS Lambda function packages. While it takes more effort to set up, it gives you full control of your setup and manual instrumentation. See [AWS Lambda manual instrumentation](/integrations/aws-lambda/manual-instrumentation/).
