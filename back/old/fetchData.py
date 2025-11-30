from ytmusicapi import YTMusic, OAuthCredentials
import time

client_id="372984217280-b3t5jshvn7kcuito5hdhgpfec9rp8frt.apps.googleusercontent.com"
client_secret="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"
yt = YTMusic('oauth.json', oauth_credentials=OAuthCredentials(client_id=client_id, client_secret=client_secret))
print(yt.get_watch_playlist("JGPB_IvmAJI"))