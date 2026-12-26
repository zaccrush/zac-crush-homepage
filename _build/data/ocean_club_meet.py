"""The day Ocean Club and Bảo Lộc Sport Club shared the mat, December 26, 2026: the first section of /gyms/vietnam/ocean-club/. Built by _build/oceanclub.py.

Zac asked for it the same day: an introduction, the matches one by one, the exciting moments, and the boxing (two bouts, two rounds each, one round on and one round off) as a film of its own that shows the community in Lâm Đồng. Then the open mat.
Bảo Lộc Sport Club's name is read off the shirts. Whether the day's two teams were simply the two clubs isn't confirmed, so the page never says so. No fighter or grappler is named, no result is claimed that the videos don't show, and nobody's age is given.
Another video from that day: assets/video/oc-KEY.mp4 (4:5, metadata stripped) and .jpg, the picture oc-KEY in images.json, then a line in MATCHES. The page picks it up.
"""
DAY = "2026-12-26"
CLUB = "https://www.facebook.com/p/BAO-LOC-SPORT-CLUB-100079872203790/"
INTRO = dict(key="meet-intro", secs=72, t=("Một ngày, một tấm thảm.", "One day, one mat."), d="People came from all over Lâm Đồng to Jiu-Jitsu Ocean Club on December 26, 2026. The introduction to the day Ocean Club met Bảo Lộc Sport Club, filmed by Zac Crush.",
    p=[("Buổi sáng, đây là một phòng tập. Buổi chiều, người từ khắp Lâm Đồng ngồi kín quanh thảm.", "In the morning this was a gym. By the afternoon, people from all over Lâm Đồng were sitting around the mat."),
       ("Hai đội. Vật, jiu-jitsu, rồi đến quyền anh.", "Two teams. Wrestling, jiu-jitsu, and then boxing.")])
BOXING = dict(key="meet-boxing", secs=162, t=("Một hiệp đánh, một hiệp nghỉ.", "One round on, one round off."), d="Two bouts, two rounds each, taking turns on one mat at Jiu-Jitsu Ocean Club in Lâm Đồng: a boxing bout and a kickboxing bout that goes to the ground, December 26, 2026.",
    p=[("Hai trận, mỗi trận hai hiệp, đánh xen kẽ. Cặp này ngồi xuống nghỉ thì cặp kia bước vào, nên lúc nào trên thảm cũng có trận.", "Two bouts, two rounds each, taking turns. When one pair sat down, the other stepped in, so there was always a fight on the mat."),
       ("Hết trận quyền anh, trọng tài giơ tay cả hai người. Sau lưng áo của Ocean Club có hai câu: “Võ thuật là đam mê. Thể thao là cuộc sống!”", "When the boxing was over, the referee raised both boxers’ hands. On the back of the Ocean Club shirt it says: “Martial arts is passion. Sport is life!”")])
MOMENTS = dict(key="meet-moments", secs=56, t=("Nghe tiếng thảm.", "Listen to the mat."), d="The loudest moments of the day Ocean Club met Bảo Lộc Sport Club: takedowns, scrambles, gloves and a very happy crowd, December 26, 2026.",
    p=[("Những cú vật, những cú đấm, và những tiếng hò reo lớn nhất trong ngày. Bật tiếng lên.", "The takedowns, the punches and the loudest cheers of the day. Turn the sound up.")])
# in the order they happened
MATCHES = [
    dict(key="match-boys-1", secs=30, t=("Hai em mở màn", "The kids open the show"), d="Two young grapplers in one of the first matches at Jiu-Jitsu Ocean Club on the day Bảo Lộc Sport Club came."),
    dict(key="match-big", secs=107, t=("Áo đen, áo trắng", "Black shirt, white shirt"), d="A long, hard grappling match at Jiu-Jitsu Ocean Club, in front of a full room, with Coach Biển as the referee."),
    dict(key="match-boys-2", secs=43, t=("Áo đỏ, quần trắng", "Red shirt, white trousers"), d="Two young grapplers go from the feet to the ground at Jiu-Jitsu Ocean Club, with Coach Biển watching closely."),
    dict(key="match-girls", secs=24, t=("Trượt ra khỏi thảm", "Right off the mat"), d="Two young grapplers go so hard that they slide off the edge of the mat at Jiu-Jitsu Ocean Club."),
    dict(key="match-white", secs=69, t=("Hai áo trắng", "Two white shirts"), d="A grappling match between two white shirts at Jiu-Jitsu Ocean Club, with Coach Biển as the referee."),
    dict(key="match-women", secs=117, t=("Không ai chịu thua", "Nobody gives an inch"), d="Two grapplers in black fight for every grip at Jiu-Jitsu Ocean Club, on the feet and on the ground."),
]
OPEN = dict(key="meet-openmat", secs=35, t=("Ba giờ chiều. Mở thảm.", "Three o’clock. Open mat."), d="After the matches, everybody got on the mat together at Jiu-Jitsu Ocean Club: the open mat on December 26, 2026.",
    p=[("Đấu xong, thầy Biển gọi mọi người vào thảm. Lúc nãy còn là đối thủ, giờ là bạn tập.", "When the matches were done, Coach Biển called everybody onto the mat. A minute ago they were opponents. Now they were training partners.")])
