from modules.video_processor import process_video

video_path = r"D:\CricketHighlightsAi\uploads\Simmons and Russell Upset Hosts. India vs West Indies  ICC Mens WT20 Semi-Final 2016 - Highlights.mp4"

events = process_video(video_path)

print(events)