# Troubleshooting


Learn how to troubleshoot your Cron Monitoring setup.


**How do I send an attachment with a check-in (such as a log output)?**

Attachments aren't supported by our Java SDK yet. For now, you can use the [check-in attachments API](/product/monitors-and-alerts/monitors/crons/getting-started/http/#check-in-attachment-optional).


**Why aren**

You may not have [linked errors to your monitor](/crons/#connecting-errors-to-cron-monitors).


**Why am I not receiving alerts when my monitor fails?**

You may not have [set up alerts for your monitor](/crons/#alerts).


**What is the crons data retention policy for check-ins?**

Our current data retention policy is 90 days.


**Do you support a monitor schedule with a six-field crontab expression?**

Currently, we only support crontab expressions with five fields.
