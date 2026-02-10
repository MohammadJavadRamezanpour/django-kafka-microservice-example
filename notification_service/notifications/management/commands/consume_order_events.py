from django.core.management.base import BaseCommand

from notifications.event_handlers import handle_order_created_event
from notifications.kafka_consumer import build_consumer


class Command(BaseCommand):
    help = "Consume `order_created` events from Kafka and persist notifications."

    def add_arguments(self, parser):
        parser.add_argument(
            "--max-messages",
            type=int,
            default=0,
            help="Stop after N Kafka messages (0 means run forever).",
        )

    def handle(self, *args, **options):
        max_messages = options["max_messages"]
        processed = 0

        self.stdout.write(self.style.SUCCESS("Starting Kafka consumer..."))
        consumer = build_consumer()

        try:
            while True:
                for message in consumer:
                    created = handle_order_created_event(message.value)
                    if created is not None:
                        self.stdout.write(
                            f"Stored notification #{created.id} for order {created.order_id}"
                        )
                    else:
                        self.stdout.write("Skipped invalid payload")

                    processed += 1
                    if max_messages and processed >= max_messages:
                        self.stdout.write(self.style.SUCCESS("Max messages reached, exiting."))
                        return
        except KeyboardInterrupt:
            self.stdout.write(self.style.WARNING("Interrupted by user."))
        finally:
            consumer.close()
