"""Jiu-Jitsu Ocean Club: everything on /gyms/vietnam/ocean-club/. Built by _build/oceanclub.py.

Filmed by Zac on Christmas Day 2026 (December 25). Never say on the page when the children's classes are. Files: assets/video/ocean-club-*.
The page is in Vietnamese and English at the same time, side by side, with no language switch (Zac: "beautifully together").
The heavy line is always what was said, or the Vietnamese; the light line is the translation. Every text here is a pair: (Vietnamese, English).

The children have names, profiles and videos of their own in data/ocean_club_kids.py. That file goes in only once Zac says the parents have agreed.
First names only: no surnames, ages or schools. A child whose parents change their mind comes out the same day: delete the block, the video and the oc-NN pictures.
"""
D = "2026-12-25"
# a, b: when the line starts and ends in the video; s: the language they spoke
ADULTS = [
    dict(key="bien", who="Biển", s="vi", file="ocean-club-bien", secs=7, pic="oc-bien", title=("Chủ phòng tập", "He owns the gym"), lines=[
        (1.1, 2.4, "Tôi là Biển,", "I’m Biển,"), (2.5, 3.9, "chủ phòng tập ở tại đây.", "the owner of this gym."),
        (4.1, 5.2, "Tôi rất thích Jiu Jitsu", "I really love jiu-jitsu,"), (5.28, 6.8, "và chia sẻ với các bạn.", "and sharing it with all of you.")]),
    dict(key="mirko", who="Mirko Horn", s="en", file="ocean-club-friend", secs=12, pic="oc-friend", title=("Bạn thân của tôi", "My best friend"),
        more=[(("Cuộc phỏng vấn ngày Giáng Sinh", "Our Christmas interview"), "/interviews/mirko-horn/"), (("Tập podcast của anh ấy", "His podcast episode"), "/vietnam-grappling-podcast/?ep=7"), (("Tôi đấu với Mirko, 2023", "Mirko against me, 2023"), "/malaysia/#matches")], lines=[
        (.4, 2.75, "Tôi thích Jiu Jitsu vì được gặp nhiều người mới…", "I like jiu-jitsu because I meet new people…"), (2.8, 5.6, "những phòng tập tuyệt vời như Ocean Jiu Jitsu Club.", "such awesome gyms, like the Ocean Jiu Jitsu Club."),
        (5.8, 9.0, "Và tất nhiên, một ngày nào đó tôi sẽ mạnh như thần tượng của tôi, Zac.", "And obviously, one day I will be as strong as my idol, Zac."),
        (9.2, 12.4, "Hơn nữa, nó giúp tôi tránh xa rắc rối, chắc bạn hiểu ý tôi.", "And on top of that, it keeps me out of trouble, if you know what I mean.")]),
]
# in the order they happened; lines: what Zac says in the clip
PRACTICE = [
    dict(key="flex", secs=10, t=("Cả lớp gồng lên nào!", "Everybody flex!"), d="The whole Ocean Club class lines up in the evening sun and flexes for Zac Crush’s camera, ending with Coach Biển."),
    dict(key="rolls", secs=11, t=("Lăn một vòng, rồi lao thẳng vào máy quay", "Forward rolls, straight at my camera"), d="Ocean Club grapplers warm up with forward rolls and jumps on a sunlit mat."),
    dict(key="cartwheels", secs=27, t=("Nhào lộn khi nắng sắp tắt", "Cartwheels in the last of the sun"), d="Cartwheels and handstands at Jiu-Jitsu Ocean Club as the sun goes down on Christmas Day."),
    dict(key="hello", secs=9, t=("Vẫy tay chào một cái", "A wave on the way past"), d="A wave at the camera, and a look around the Ocean Club mat on Christmas Day."),
    dict(key="thrown", secs=22, t=("Thầy Zac nằm thảm. Hai lần.", "Coach Zac on the mat. Twice."), d="Zac Crush trains with one of the Ocean Club grapplers, who takes him down twice."),
    dict(key="grips", secs=14, t=("Trước hết, giành thế tay", "First, win the grips"), d="Young grapplers at Ocean Club practise fighting for the grip."),
    dict(key="lesson", secs=43, t=("Bài học: hông sát hông, rồi mới nhấc", "The lesson: hip to hip, then lift"), s="en", d="Zac Crush teaches the body-lock lift: don’t lift straight up, go to the side, hip to hip.", lines=[
        (3.4, 14.9, "Tôi không nhấc thẳng lên thế này, vì nếu ai nhấc tôi từ đây, tôi chỉ cần hạ trọng tâm thật nặng xuống.", "I’m not going to lift him up like this, because if he tries to lift me from there, I’m just going to lower my weight very hard."),
        (15.0, 22.6, "Tôi vào bên hông, hông sát hông, như thế này.", "I’m going to come to the side, hip to hip, like this.")]),
    dict(key="your-turn", secs=101, t=("Tôi vật em ấy. Rồi em ấy vật lại tôi.", "I throw him. Then he throws me."), s="en", d="The class tries the lift. Zac Crush throws a student, and then the student throws him.", lines=[
        (42.0, 45.0, "Đừng để chân tôi chạm đất.", "You don’t want my feet touching the ground."), (46.0, 48.6, "Nhấc ngang sang một bên.", "You’re taking it sideways.")]),
    dict(key="sideways", secs=75, t=("Nhấc ngang, rồi đến lượt cả lớp", "Lift him sideways. Then everyone tries."), s="en", d="Zac Crush shows the sideways lift, and the whole class practises it in pairs.", lines=[
        (3.6, 6.6, "Phải đi ngang, như thế này.", "You want to go sideways, like this.")]),
    dict(key="back", secs=20, t=("Ra sau lưng, siết cổ, rồi cười", "Takes the back, gets the choke, then a grin"), d="Two Ocean Club grapplers go from a takedown to back control and a choke, and laugh about it."),
    dict(key="little", secs=17, t=("Nhỏ mà không ngán ai", "Small, and not scared of anyone"), d="One of the smallest grapplers at Ocean Club wrestles a bigger partner while Zac Crush cheers them on."),
    dict(key="over", secs=12, t=("Một vòng trên không", "All the way over"), d="A throw that goes all the way over, during takedown practice at Ocean Club."),
]
GAMES = [
    dict(key="game-1", secs=94, t=("Hơn một phút rưỡi, không ai chịu ai", "A minute and a half, and nobody gives in"), d="The first wrestling game of the night at Ocean Club, with Coach Biển as the referee."),
    dict(key="game-2", secs=52, t=("Đấu xong thì ôm nhau một cái", "It ends with a hug"), d="Two grapplers go hard, and hug when it’s over."),
    dict(key="game-3", secs=41, t=("Khởi động kỹ rồi mới vào trận", "He stretches first, like a pro"), d="One grappler warms up properly before his wrestling game, and Coach Biển lifts the winner’s arm at the end."),
    dict(key="handshake", secs=11, t=("Đập tay với thầy Biển", "High five from Coach Biển"), d="A high five and a handshake after a wrestling game at Ocean Club."),
]
MAIN = dict(key="main-event", secs=462, t=("Trận chính", "The main event"), s="en", d="Almost eight minutes of grappling between two Ocean Club teammates on Christmas Day 2026, with Coach Biển as the referee.",
    p=("Gần tám phút. Hai lần có thế khóa tay, hai lần buông ra để bạn không bị đau. Ngoài thảm, chúng tôi bảo nhau: ở đây có thầy giỏi.", "Almost eight minutes. Twice he had the armbar, and twice he let go so his teammate wouldn’t get hurt. On the side we said the same thing: they have a good coach."), lines=[
        (361.4, 363.5, "Mà nó có thế khóa tay hai lần rồi đấy.", "But he had the armbar twice."), (363.55, 364.9, "Rồi nó lại buông ra.", "And then he let go."), (365.0, 366.5, "Nó cẩn thận lắm.", "He was very careful."),
        (367.5, 369.2, "Ở đây có thầy giỏi.", "They have a good coach."), (370.8, 372.4, "Không ai được chấn thương.", "No injury allowed.")])
# after the last match, in the order they happened. They came out of Zac's iCloud on December 27
AFTER = [
    dict(key="team-photo", secs=24, tall=0, t=("Đứng sát vào, chụp hình nào!", "Squeeze in for the team photo!"), d="The whole Ocean Club class poses for a team photo with Zac Crush, Mirko Horn and Coach Biển on Christmas Day."),
    dict(key="handshakes", secs=53, tall=0, t=("Cúi chào, rồi bắt tay từng người", "A bow, and a handshake for everyone"), d="After practice the class lines up at Ocean Club, and everybody shakes hands, starting with Coach Biển."),
    dict(key="muscles", secs=24, t=("Một, hai, ba, gồng!", "One, two, three, flex!"), d="Mirko Horn and Zac Crush flex with two of the young Ocean Club grapplers."),
    dict(key="poses", secs=20, t=("Gồng chưa đủ. Gồng nữa!", "Flex. No, more."), d="Zac Crush, Mirko Horn and an Ocean Club grappler flex for the camera."),
]
QA = [
    (("Ngày 26 tháng 12, 2026 có gì ở Ocean Club?", "What happened at Ocean Club on December 26, 2026?"), ("Ocean Club gặp Bảo Lộc Sport Club: hai trận đánh đứng xen kẽ, mỗi trận hai hiệp, sáu trận jiu-jitsu và vật có trên trang này, rồi open mat lúc ba giờ chiều. Người đến từ khắp Lâm Đồng.", "Ocean Club met Bảo Lộc Sport Club: two bouts of two rounds each, taking turns, the six grappling matches on this page, and an open mat at three o’clock. People came from all over Lâm Đồng.")),
    (("Jiu-Jitsu Ocean Club ở đâu?", "Where is Jiu-Jitsu Ocean Club?"), ("Ở Tân Hà Lâm Hà, Lâm Đồng, vùng Tây Nguyên. Từ trung tâm Đà Lạt khoảng 53 km, hơn một tiếng đi ô tô.", "In Tân Hà Lâm Hà, Lâm Đồng, in Vietnam’s Central Highlands. From the middle of Đà Lạt it’s about 53 km, a little over an hour by car.")),
    (("Ai là chủ Ocean Club?", "Who runs Ocean Club?"), ("Thầy Trần Đình Biển, vừa là chủ phòng tập vừa là huấn luyện viên.", "Trần Đình Biển. He’s the owner and the coach.")),
    (("Trẻ em có tập ở Ocean Club không?", "Do children train at Ocean Club?"), ("Có. Trẻ em, thiếu niên và người lớn tập chung một thảm, như bạn thấy trong các video.", "Yes. Children, teenagers and adults share one mat, as you can see in the videos.")),
    (("Sắp tới ở Ocean Club có gì?", "What’s next at Ocean Club?"), ("Da Lat Superfights, thứ Bảy, ngày 20 tháng 2, 2027.", "Da Lat Superfights, on Saturday, February 20, 2027.")),
]
