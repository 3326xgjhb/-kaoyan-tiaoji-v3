import urllib.request
import os

screenshots = [
    ("https://chat-image.stepfun.com/tos-cn-i-9xxiciwj9y/9ff8343a3ac64db4b4967ff089ea81a2~tplv-9xxiciwj9y-image.image", "01-home.png"),
    ("https://chat-image.stepfun.com/tos-cn-i-9xxiciwj9y/28a5c0bc684e4719a0649e727b6ea2f4~tplv-9xxiciwj9y-image.image", "02-schools.png"),
    ("https://chat-image.stepfun.com/tos-cn-i-9xxiciwj9y/50f17a813cf34db499478d31662ead84~tplv-9xxiciwj9y-image.image", "03-tiaoji.png"),
    ("https://chat-image.stepfun.com/tos-cn-i-9xxiciwj9y/f3367408b9144ecba667504c561eb408~tplv-9xxiciwj9y-image.image", "04-recommend.png"),
    ("https://chat-image.stepfun.com/tos-cn-i-9xxiciwj9y/274f126cabfd4d95b0e551b3679abce8~tplv-9xxiciwj9y-image.image", "05-stats.png"),
]

out_dir = r"E:\IT\code\ziyoutiaoji1\screenshots"
os.makedirs(out_dir, exist_ok=True)

for url, name in screenshots:
    path = os.path.join(out_dir, name)
    print(f"下载 {name}...", end=" ")
    try:
        urllib.request.urlretrieve(url, path)
        size = os.path.getsize(path)
        print(f"OK ({size} bytes)")
    except Exception as e:
        print(f"失败: {e}")
