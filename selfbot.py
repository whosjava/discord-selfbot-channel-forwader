import requests
import time
import json

# =============================================
# CONFIGURATION - ADD YOUR CHANNELS & WEBHOOKS
# =============================================


#to make faster or slower change the time.sleep(0.3) to your desired time in seconds



#simple discord script that allows you to forward messages from multiple channels to your webhook through your account aka selfbotting
#YOUR DISCORD ACCOUNT TOKEN 
USER_TOKEN = "YOUR_DISCORD_ACCOUNT_TOKEN"

# change the channel id to the channel u want to forwaded from and the webhook to where it will get sent
CHANNEL_WEBHOOKS = {
    1500195270275895316: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1453088244718768148: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1398121773878218902: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1493807127255318681: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1434712339659227187: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1402076098954793003: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1452944495967604746: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1494901526681096192: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1459327352575234159: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1383545892451123360: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1438917243978252318: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5",
    1456638713500008619: "https://discord.com/api/webhooks/1501703254436876401/QFQ6p8u2I0SJnRxu_3LUI5ncR-l-IFCLaCDzhWdRjIzlSGNTPiN1FrffcMfXF6g0euY5"
}


# =============================================
# DISCORD API
# =============================================

headers = {
    'Authorization': USER_TOKEN,
    'Content-Type': 'application/json',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

# Track last message ID per channel
last_message_ids = {}

def get_messages(channel_id):
    """Get latest messages from a channel"""
    url = f"https://discord.com/api/v9/channels/{channel_id}/messages"
    params = {'limit': 10}
    
    if channel_id in last_message_ids:
        params['after'] = last_message_ids[channel_id]
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 429:
            retry_after = response.json().get('retry_after', 5)
            print(f"⚠️ Rate limited on {channel_id} - waiting {retry_after}s")
            time.sleep(retry_after)
            return []
        else:
            print(f"⚠️ Channel {channel_id} returned {response.status_code}")
            return []
    except Exception as e:
        print(f"❌ Error fetching from {channel_id}: {e}")
        return []

def forward_to_webhook(message, webhook_url, channel_id):
    """Forward message to specific webhook"""
    try:
        author = message.get('author', {})
        content = message.get('content', '')
        embeds = message.get('embeds', [])
        attachments = message.get('attachments', [])
        
        # ===== CUSTOM FILTERING =====
        if content:
            content = content.replace("UNWO'S OG TRACKING SERVICE", "KOODAS OG TRACKING SERVICE")
            content = content.replace("UNWO'S", "KOODAS")
            content = content.replace("@Live OG Spawner Ping", "")
            
            lines = content.split('\n')
            filtered_lines = []
            
            for line in lines:
                if "React below to get the" in line:
                    continue
                if "React to the message here:" in line:
                    continue
                if "〔💎〕og-spawns" in line:
                    continue
                filtered_lines.append(line)
            
            content = '\n'.join(filtered_lines).strip()
        # ===== END FILTERING =====
        
        # Build webhook data - USE ORIGINAL AUTHOR
        webhook_data = {
            'username': author.get('username', 'Unknown'),
            'avatar_url': f"https://cdn.discordapp.com/avatars/{author.get('id')}/{author.get('avatar')}.png" if author.get('avatar') else None
        }
        
        # Add content
        if content:
            webhook_data['content'] = content
        
        # Add embeds
        if embeds:
            webhook_data['embeds'] = embeds
        
        # Add attachments
        if attachments:
            urls = '\n'.join([att['url'] for att in attachments])
            if 'content' in webhook_data:
                webhook_data['content'] += f"\n{urls}"
            else:
                webhook_data['content'] = urls
        
        # If nothing to send, add invisible char
        if not webhook_data.get('content') and not embeds:
            webhook_data['content'] = '​'
        
        # Send to webhook
        response = requests.post(webhook_url, json=webhook_data, timeout=10)
        
        if response.status_code in [200, 204]:
            print(f"✅ Forwarded from channel {channel_id}")
        else:
            print(f"⚠️ Webhook for {channel_id} returned {response.status_code}")
    
    except Exception as e:
        print(f"❌ Forward error for {channel_id}: {e}")
def main():
    print("=" * 60)
    print("MULTI-CHANNEL DISCORD FORWARDER")
    print("=" * 60)
    print(f"Monitoring {len(CHANNEL_WEBHOOKS)} channel(s):")
    for ch_id in CHANNEL_WEBHOOKS.keys():
        print(f"  - {ch_id}")
    print(f"Polling every 0.3 seconds")
    print("=" * 60)
    
    # Initialize last_message_ids for each channel
    for channel_id in CHANNEL_WEBHOOKS.keys():
        messages = get_messages(channel_id)
        if messages:
            last_message_ids[channel_id] = messages[0]['id']
            print(f"✅ Started monitoring {channel_id}")
        time.sleep(0.5)
    
    print("\n🟢 All channels initialized - monitoring...\n")
    
    while True:
        try:
            # Check each channel
            for channel_id, webhook_url in CHANNEL_WEBHOOKS.items():
                messages = get_messages(channel_id)
                
                if messages:
                    for message in reversed(messages):
                        msg_id = message['id']
                        
                        # Skip if already seen
                        if channel_id in last_message_ids and int(msg_id) <= int(last_message_ids[channel_id]):
                            continue
                        
                        # Forward to this channel's webhook
                        forward_to_webhook(message, webhook_url, channel_id)
                        
                        # Update last seen
                        last_message_ids[channel_id] = msg_id
                
                # Small delay between channels
                time.sleep(0.3)
            
            # Delay before next cycle
            time.sleep(0.3)
        
        except KeyboardInterrupt:
            print("\n✅ Stopped by user")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            time.sleep(5)

if __name__ == "__main__":
    print("Starting multi-channel forwarder...")
    print("⚠️ Uses Discord API - may violate ToS\n")
    main()
