"""The Vietnamese page of the Vietnam gyms, /gyms/vietnam/vi/ (built by _build/gyms.py). Names, addresses, sites and maps come from gyms_data.py: change them there. Here are only the words, one entry per gym, in the same order of facts as the English.
Target searches (Google's own suggestions, December 27, 2026): "học bjj ở tphcm", "học bjj ở hà nội", "học bjj ở đâu", "học bjj là gì". No prices: the gyms set them, and they change.
Written by Claude: a native speaker reads it before it goes live, and again when it changes."""
T = dict(
 title="Học BJJ ở TPHCM, Hà Nội, Đà Nẵng: {n} phòng tập BJJ và MMA",
 desc="Học BJJ, MMA và Muay Thái ở đâu? {n} phòng tập ở TPHCM, Hà Nội, Đà Nẵng, Hội An và Lâm Đồng, kèm địa chỉ, từ Zac Crush, người tổ chức Saigon Superfights.",
 h1="Học BJJ và MMA ở Việt Nam",
 lede="Tôi từng dạy ở đây, thi đấu ở đây và tổ chức năm kỳ Superfights ở đây. Phần lớn các phòng tập này đã gửi võ sĩ đến sàn đấu của tôi. Ở Sài Gòn, mỗi ngày bạn tập một nơi cũng chẳng ai trách.",
 train="Tập ở đâu", vn="Việt Nam", see="Xem các phòng tập", langs="Ngôn ngữ", ogalt="Học BJJ và MMA ở Việt Nam, Zac Crush giới thiệu",
 lp=("Tôi ở Liên Phong một tháng.", "Phòng tập của Johnny Trí Nguyễn ở Sài Gòn, có lồng sắt ở góc phòng và một chú chó trên thảm. Tôi dạy vật. Rồi tôi cầm micro đi quanh phòng, và ba người tôi trò chuyện đã vô địch mười tuần sau đó.", "Xem 12 cuộc phỏng vấn", "Xem buổi tập"),
 know=("Những nơi tôi biết", "Phòng tập nào ở đây cũng có câu chuyện trên trang này. Bấm vào để gặp mọi người."),
 more=("Thêm chỗ tập", "Tôi chưa có câu chuyện nào từ đây. Biết đâu bạn sẽ mang đến cho tôi."),
 note="Phòng tập có thể đổi địa chỉ, lịch học cũng thay đổi, nên hãy nhắn tin trước khi đến.", run="Bạn có phòng tập?", tell="Kể cho tôi nghe",
 qa_h="Hỏi nhanh đáp gọn", web="Trang web", fb="Trang Facebook", club="Trang câu lạc bộ", map="Bản đồ",
 compete=("Tập rồi thì thi đấu thôi.", "Da Lat Superfights diễn ra thứ Bảy, 20/2/2027. Đai nào cũng được, phòng tập nào cũng được.", "Đăng ký thi đấu"))
GROUPS = {"Saigon": ("Sài Gòn (TPHCM)", "Các phòng tập ở đây tập chung với nhau. Đó là điều hay nhất của thành phố này."),
 "Central Vietnam": ("Miền Trung", "Chúng tôi tổ chức kỳ Vietnam Grappling Invitational đầu tiên ở đây, trong một võ đài bằng tre."),
 "The highlands": ("Cao nguyên", "Sân nhà của Da Lat Superfights, ngày 20/2/2027."),
 "Hanoi": ("Hà Nội", "Khi Dung Pham chuyển đến đây năm 2014, cả thành phố chỉ có một phòng tập jiu-jitsu.")}
# name: (area, line, does, link labels in the same order as in gyms_data.py)
GYMS = {
 "Arkain Grappling": ("Quận 7", "Pato là huấn luyện viên trưởng, cùng sáng lập với Hiep Nguyen, người dạy vật. Võ sĩ của họ có mặt ở các sự kiện của tôi từ kỳ đầu tiên.", "Jiu-jitsu mặc gi, no-gi và vật", ["Bên trong Arkain", "Tôi phỏng vấn Pato", "Hiep trên podcast"]),
 "Team Shark Saigon": ("An Khánh", "Alex Jung mở phòng tập năm 2021, ngay trước đợt giãn cách, và tập một mình suốt nhiều tháng. Giờ thì phòng đầy trẻ em. Over/Under Submission Grappling cũng tập ở đây.", "Jiu-jitsu mặc gi và no-gi, có lớp trẻ em", ["Gặp đội cá mập", "Alex trên podcast"]),
 "RAM Muay Thai": ("Thảo Điền", "Saigon Superfights diễn ra trên võ đài của họ. Các đêm thứ Năm của tôi cũng vậy. Nếu bạn chưa từng đá một cú nào, hãy bắt đầu ở đây.", "Muay Thái, nhận cả người mới", ["Mọi đêm đấu trên võ đài này", "Superfights V"]),
 "Gisdio": ("Quận 1, Quận 3 và Gò Vấp", "Chỉ tập mặc gi, và rất nghiêm túc trong việc dạy trẻ em. Tôi gặp Pato ở buổi giao lưu mùa hè của họ.", "Jiu-jitsu mặc gi, có lớp trẻ em", ["Bên trong Gisdio", "Phim của tôi về Gisdio"]),
 "Dragon MMA": ("Phú Nhuận", "Họ cho chúng tôi mượn phòng tập trong hai kỳ Saigon Superfights đầu tiên mà không đòi hỏi gì. Tôi không quên điều đó.", "MMA, jiu-jitsu, vật và kickboxing", ["Nơi Superfights ra đời", "Kỳ Superfights đầu tiên"]),
 "Liên Phong": ("Quận 7", "Phòng tập của Johnny Trí Nguyễn. Năm 2024 tôi dạy vật ở đây một tháng và phỏng vấn mọi người trên thảm. Ba người trong số họ giành đai mười tuần sau đó.", "MMA", ["Một tháng ở Liên Phong", "Tôi phỏng vấn Johnny"]),
 "Sói Jiu-Jitsu": ("TPHCM", "Anh em đúng nghĩa. Quách Vĩ Minh từ đây ra và vô địch hạng 66 kg ở Superfights II.", "Jiu-jitsu", ["Gặp bầy sói", "Tập podcast về Sói"]),
 "Thao Dien Jiu Jitsu": ("Thảo Điền", "Kai Bro tập ở đây. Anh vào chung kết hạng 66 kg ở Superfights II.", "Jiu-jitsu, có lớp cho trẻ em và người mới", ["Gặp các huấn luyện viên", "Superfights II"]),
 "10th Planet Saigon": ("Thủ Đức", "Phòng tập 10th Planet chính thức đầu tiên ở Việt Nam. Nơi này mở cửa sau khi Michael Hillebrand từ Oakland sang dạy một buổi seminar cho chúng tôi.", "Jiu-jitsu no-gi, có lớp trẻ em", ["10th Planet đến Sài Gòn thế nào", "Tôi phỏng vấn Michael"]),
 "Jiboia Martial Arts": ("An Phú An Khánh", "Trước đây là C88, nơi tôi dạy vật vào mùa hè 2023. Robson Oliveira, biệt danh Monkey King, cũng từng dạy ở đó.", "Jiu-jitsu mặc gi và no-gi, boxing, Muay Thái và MMA", ["Gặp các huấn luyện viên", "Tôi trò chuyện với Robson"]),
 "BJJ Hoi An": ("Hội An", "Bạn tập dưới tán cây. Chúng tôi cùng sáng lập giải Invitational, và khó có chỗ nào để grappling đẹp hơn thế.", "Jiu-jitsu và Muay Thái", ["Bên trong võ đài tre", "Giải Invitational"]),
 "Renzo Gracie Da Nang": ("Đà Nẵng", "Nửa còn lại của giải Invitational. Ivan, một người của họ, thắng trận bằng đòn calf slicer.", "Jiu-jitsu", ["Gặp cả đội", "Các trận đấu"]),
 "Jiu-Jitsu Ocean Club": ("Tân Hà Lâm Hà, Lâm Đồng", "Thảm tập rất rộng, một dãy bao cát và cả gia đình cùng tập. Tôi đã dạy vật hai ngày ở đây. Cách trung tâm Đà Lạt khoảng 53 km.", "Jiu-jitsu", ["Boxing, grappling và Giáng sinh ở câu lạc bộ", "Đi một vòng phòng tập"]),
 "Ronin BJJ": ("Hà Nội", "Arnaud Lepont sáng lập. Anh đi từ nhân viên kế toán ngân hàng đến ONE Championship, và đã kể tôi nghe toàn bộ câu chuyện.", "Jiu-jitsu", ["Từ ngân hàng đến lồng đấu", "Tôi phỏng vấn Arnaud"]),
 "Vietnam Top Team": ("Hà Nội", "Phạm Lê Hoàng Linh từ đây vào Sài Gòn và thắng trận chính ở Superfights II.", "MMA và jiu-jitsu", ["Trận đấu chính", "Superfights II"]),
 "Saigon Sports Club": ("Quận 7, TPHCM", "Câu lạc bộ lớn, môn nào cũng có một ít dưới cùng một mái nhà.", "Boxing, Muay Thái, MMA và grappling no-gi", ["Câu lạc bộ và nhà vô địch"])}
QA = [("Học BJJ ở TPHCM ở đâu?", "Arkain Grappling ở Quận 7, Team Shark Saigon, Thao Dien Jiu Jitsu, Sói Jiu-Jitsu, Gisdio ở Quận 1 và 10th Planet Saigon đều có lớp. Gisdio chỉ tập mặc gi, còn 10th Planet chỉ tập no-gi."),
 ("Học BJJ ở Hà Nội ở đâu?", "Ronin BJJ có lớp ở ngõ 274 Nguyễn Lân và Times City. Vietnam Top Team ở 153 Đội Cấn, Ba Đình dạy cả MMA và jiu-jitsu."),
 ("Học BJJ ở Đà Nẵng và Hội An ở đâu?", "Renzo Gracie Da Nang ở Đà Nẵng và BJJ Hoi An ở 45 Cửa Đại, Hội An."),
 ("BJJ là gì?", "BJJ là viết tắt của Brazilian jiu-jitsu, môn võ vật dưới sàn. Bạn đưa đối thủ xuống, kiểm soát vị trí, rồi kết thúc bằng đòn siết hoặc khóa. Không có đấm đá."),
 ("Mặc gi và no-gi khác nhau thế nào?", "Mặc gi là tập với võ phục, được nắm áo và quần. No-gi là tập với áo bó và quần ngắn, không nắm quần áo, nên nhịp độ thường nhanh hơn."),
 ("Học phí bao nhiêu?", "Mỗi phòng tập có mức riêng và hay thay đổi, nên trang này không ghi giá. Hãy nhắn thẳng cho phòng tập và hỏi luôn về buổi tập thử."),
 ("Tôi có thể thi đấu ở đâu?", "Da Lat Superfights diễn ra ngày 20/2/2027, và Street Jiu Jitsu ở Sài Gòn ngày 27/2/2027.")]
