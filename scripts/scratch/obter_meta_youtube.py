import urllib.request
import re
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = 'https://www.youtube.com/watch?v=Ubom7CDwQbw'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})

try:
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode('utf-8', errors='ignore')

    title_m = re.search(r'<title>(.*?)</title>', html)
    print('Raw Title Tag:', title_m.group(1) if title_m else 'None')

    # Busca em ytInitialPlayerResponse
    player_m = re.search(r'ytInitialPlayerResponse\s*=\s*({.+?});(?:var|\s*</script>)', html)
    if player_m:
        try:
            d = json.loads(player_m.group(1))
            vd = d.get('videoDetails', {})
            print('Player Title:', vd.get('title'))
            print('Player Author:', vd.get('author'))
            print('Channel ID:', vd.get('channelId'))
            print('Duration Sec:', vd.get('lengthSeconds'))
            print('Views:', vd.get('viewCount'))
            print('Short Description:', vd.get('shortDescription', '')[:200])
        except Exception as e:
            print('JSON parse error in player response:', e)
    else:
        # Fallback regex
        author_m = re.search(r'"author":"(.*?)"', html)
        print('Regex Author:', author_m.group(1) if author_m else 'None')
except Exception as e:
    print('Request error:', e)
