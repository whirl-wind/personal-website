from pathlib import Path

videos = sorted(Path(".").glob("*.mp4"))

print("## Qualitative Results\n")

print("""
<style>
.wide-video-gallery {
    width: 95vw;
    max-width: 1800px;
    position: relative;
    left: 50%;
    transform: translateX(-50%);
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin-top: 20px;
    margin-bottom: 30px;
}

.wide-video-gallery video {
    width: 100%;
    display: block;
    background: white;
}

@media (max-width: 768px) {
    .wide-video-gallery {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}
</style>

<div class="wide-video-gallery">
""")

for video in videos:
    print(f'''
  <div>
    <video autoplay loop muted playsinline>
      <source src="videos/{video.name}" type="video/mp4">
    </video>
  </div>''')

print("</div>")