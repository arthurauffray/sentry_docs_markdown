# Event Processors


Learn more about how you can add your own event processors globally or to the current scope.


You can enrich events with additional data by adding your own event processors, either on the scope level or globally. Though event processors are similar to `before-send` and `before-send-transaction`, there are two key differences:

- Event processors added with either `add-global-event-processor` or `scope.add-event-processor` run in an undetermined order, which means changes to the event may still be made after the event processor runs. `before-send` and `before-send-transaction` are guaranteed to be run last, after all other event processors, (which means they get the final version of the event right before it's sent, hence the name).
- While `before-send`, `before-send-transaction`, and processors added with `add-global-event-processor` run globally, regardless of scope, processors added with `scope.add-event-processor` only run on events captured while that scope is active.

Like `before-send` and `before-send-transaction`, event processors are passed two arguments, the event itself and [a `hint` object](/configuration/filtering/#using-hints) containing extra metadata.

<!-- Platform-specific content: enriching-events/event-processors -->
