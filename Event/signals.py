from django.conf import settings
from django.db.models.signals import post_init, post_save
from django.dispatch import receiver

from Event.models import Event
from discord_webhook import DiscordWebhook, DiscordEmbed


@receiver(post_save, sender=Event)
def discord(sender, instance, created, **kwargs):
    # only activate if a new instance has been created (not just saved)
    if created:
        event = instance  # store event instance
        webhook = DiscordWebhook(url=settings.DISCORD_WEBHOOK)  # configure webhook

        # configure webhook embed
        embed = DiscordEmbed(
            title=f"{event.title}",
            description=f"{event.description}\n\n🕙 When: {event.date.strftime('%B %d, %Y')}\n📍 Where: {event.location}\n🗣️ Host: {event.hosts}\n\nWe hope to see you all there!",
            color="1E1E1E",
        )
        # embed.set_author("Club Board", icon_url="")
        embed.set_thumbnail(url="https://i.imgur.com/vpJcAYn.png")
        embed.set_url(f"http://localhost:8000/event/{event.slug}")
        webhook.add_embed(embed)  # add embed to webhook
        webhook.username = "Suffolk Computer Science Club"
        webhook.content = "@everyone"

        # execute webhook
        webhook.execute()
