# Symfony


Symfony is a set of reusable PHP components and a PHP framework to build web applications and services. Learn how to set it up with Sentry.


## Prerequisites

- You need a [Sentry account](https://sentry.io/signup/) and project
- Your Symfony application needs to run on PHP 7.2 or later

## Install

Install the `sentry/sentry-symfony` bundle:

```bash
composer require sentry/sentry-symfony
```

If you're already using [Monolog](https://github.com/Seldaek/monolog), see the [Monolog integration docs](integrations/monolog/) for Monolog-related configuration.

## Configure

Add your DSN to your `.env` file:

```plain
###> sentry/sentry-symfony ###
SENTRY_DSN="YOUR_DSN_HERE"
###< sentry/sentry-symfony ###
```

When using Symfony Flex, the Sentry bundle is configured to be enabled in the `prod` environment only by default. You can change this behaviour in your `config/packages/sentry.yaml` and `config/bundles.php` files.

> **Warning:** In order to receive stack trace arguments in your errors, make sure to set
>   `zend.exception_ignore_args: Off` in your php.ini

## Verify

To test that Sentry is capturing unhandled exceptions, you can create the following controller:

```php
<?php

namespace App\Controller;

use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\Routing\Attribute\Route;

class SentryTestController extends AbstractController
{
    #[Route('/_sentry-test', name: 'sentry_test')]
    public function testException()
    {
        throw new \RuntimeException('Example exception.');
    }
}
```

After you visit the `/_sentry-test` page, you can view and resolve the recorded error by logging into [sentry.io](https://sentry.io) and opening your project.

## Next Steps

- Explore [practical guides](/guides/) on what to monitor, log, track, and investigate after setup
