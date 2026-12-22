"""Vietnam | UK flag language switch for the VISITOR pages (14/12/2026, Mr. Nhan). Lessons (/kien-thuc-quan-trong/…) are NOT touched: no button, no translation.
How it works: the page stays Vietnamese in WordPress; this script swaps each Vietnamese text for the English in T (hand-written,
no Google Translate). Choice is kept in localStorage 'gg_lang'. Images are never changed. Form values sent to GG stay Vietnamese.
New Vietnamese text on a visitor page = add a pair to T (check: python3 gg_lang.py --check, reads the live pages)."""
import json, os, re, sys
PAGES = {1448: "", 1710: "ve-gg/", 45: "khoa-hoc/", 47: "goc-hoc-vien/", 1712: "lien-he/", 2689: "ielts/", 2762: "toeic/", 2683: "tieng-anh-giao-tiep/", 2654: "tieng-anh-nen-tang/"}
T = {
# ---- menu, header, marquee ----
"Nhảy tới nội dung": "Skip to content", "TRANG CHỦ": "HOME", "VỀ GG": "ABOUT GG", "KHÓA HỌC": "COURSES", "GÓC HỌC VIÊN": "STUDENT CORNER", "LIÊN HỆ": "CONTACT",
"Trang chủ": "Home", "Về GG": "About GG", "Khóa học": "Courses", "Góc học viên": "Student Corner", "Liên hệ": "Contact", "Kiến thức Quan trọng": "Key Lessons",
"Tiếng Anh nền tảng": "Foundation English", "Tiếng Anh giao tiếp": "English Communication",
"GG Academy tự hào là Đối tác Bạc của IDP IELTS": "GG Academy is a proud IDP IELTS Silver Partner",
"Giáng Sinh An Lành!": "Happy Holidays!", "Lên đầu trang": "Back to top",
# ---- home ----
"Chuyên gia đào tạo": "Experts in", "– Đà Nẵng": "– Da Nang",
"Học đúng lộ trình, tiến bộ thấy rõ sau từng bài kiểm tra.": "Follow the right learning path and see clear progress after every test.",
"Thực hành Reading miễn phí – làm bài ngay:": "Free Reading practice – start now:",
"Thực hành IELTS Reading": "IELTS Reading Practice", "Thực hành TOEIC Reading": "TOEIC Reading Practice", "Học từ vựng theo chủ đề": "Learn Vocabulary by Topic",
"Đăng ký tư vấn & kiểm tra trình độ miễn phí →": "Book a free consultation & placement test →",
"Làm bài Reading ▾": "Reading Practice ▾", "Chọn khóa học phù hợp với bạn": "Choose the right course for you", "Xem khóa học →": "View course →",
"VÌ SAO CHỌN GG": "WHY CHOOSE GG", "Lý do nên học tiếng Anh tại GG Academy": "Why study English at GG Academy",
"Giáo án chuyên biệt": "Specially designed lessons",
"Nội dung học được xây dựng bài bản, bám sát mục tiêu IELTS, TOEIC và khả năng thực tế của học viên.": "Lessons are carefully structured around IELTS and TOEIC goals and each student's actual level.",
"Lộ trình học cá nhân hóa": "Personalised learning paths",
"Mỗi học viên được định hướng lộ trình phù hợp với trình độ và mục tiêu, tối ưu thời gian và hiệu quả.": "Every student follows a path that suits their level and goals, making the best use of their study time.",
"Giáo viên chuyên môn cao": "Highly qualified teachers",
"Đội ngũ giáo viên giàu kinh nghiệm, tận tâm đồng hành và hỗ trợ học viên trong suốt quá trình học.": "Our experienced and dedicated teachers support students throughout their studies.",
"Kiểm tra & đánh giá định kỳ": "Regular tests and assessment",
"Tiến độ được theo dõi thường xuyên qua các bài kiểm tra và báo cáo kết quả rõ ràng.": "Progress is monitored regularly through tests and clear progress reports.",
"Khoảnh khắc GG": "Moments at GG",
"Hôm nay": "Today", "Mỗi ngày một từ mới": "A new word every day", "Về từ hôm nay": "Back to today's word",
# ---- form + contact ----
"Tư vấn khóa học miễn phí": "Free course consultation", "TƯ VẤN KHÓA HỌC MIỄN PHÍ": "FREE COURSE CONSULTATION", "ĐĂNG KÝ TƯ VẤN KHÓA HỌC": "BOOK A COURSE CONSULTATION",
"Đăng ký để được kiểm tra trình độ miễn phí và chọn khóa học phù hợp với mục tiêu của bạn.": "Register for a free placement test and find the course that matches your goals.",
"Đăng ký ngay để nhận tư vấn, kiểm tra trình độ miễn phí và lựa chọn khóa học phù hợp với mục tiêu của bạn!": "Register now for a free consultation and placement test, and choose the course that matches your goals!",
"Đăng ký": "Register", "Bạn đang là": "You are a…", "Học sinh": "School student", "Sinh viên": "University student", "Người đi làm": "Working professional", "Phụ huynh": "Parent",
"Khóa học bạn đang quan tâm": "Course you are interested in", "Khóa nền tảng": "Foundation course", "Luyện thi IELTS": "IELTS preparation", "Luyện thi TOEIC": "TOEIC preparation",
"Chọn cơ sở gần bạn nhất": "Choose your nearest branch",
"CS1: 08 Hồ Xuân Hương, Tam Kỳ, Đà Nẵng": "Branch 1: 08 Hồ Xuân Hương, Tam Kỳ, Da Nang",
"CS2: 219 Nam Kỳ Khởi Nghĩa, Ngũ Hành Sơn, Đà Nẵng": "Branch 2: 219 Nam Kỳ Khởi Nghĩa, Ngũ Hành Sơn, Da Nang",
"Họ và tên": "Full name", "Số điện thoại": "Phone number", "Gửi thông tin": "Send",
"Địa chỉ liên hệ": "Our branches",
"08 Hồ Xuân Hương, P. Tam Kỳ, TP. Đà Nẵng": "08 Hồ Xuân Hương Street, Tam Kỳ Ward, Da Nang",
"219 Nam Kỳ Khởi Nghĩa, P. Ngũ Hành Sơn, TP. Đà Nẵng": "219 Nam Kỳ Khởi Nghĩa Street, Ngũ Hành Sơn Ward, Da Nang",
"Cơ sở 1": "Branch 1", "Cơ sở 2": "Branch 2",
"GG Languages Academy - Trung tâm IELTS & Luyện thi Tiếng Anh - Đà Nẵng": "GG Languages Academy - IELTS & English Exam Preparation Centre - Da Nang",
"GG Academy 2 - Trung tâm IELTS và TOEIC uy tín tại 219 NKKN, Đà Nẵng": "GG Academy 2 - Trusted IELTS and TOEIC Centre at 219 Nam Kỳ Khởi Nghĩa, Da Nang",
# form messages (Contact Form 7)
"Xin cảm ơn, form đã được gửi thành công.": "Thank you. Your form has been sent successfully.",
"Có lỗi xảy ra trong quá trình gửi. Xin vui lòng thử lại hoặc liên hệ người quản trị website.": "Something went wrong while sending. Please try again or contact us by phone.",
"Có một hoặc nhiều mục nhập có lỗi. Vui lòng kiểm tra và thử lại.": "One or more fields have an error. Please check and try again.",
"Vui lòng nhập dữ liệu cho trường này.": "Please fill in this field.", "Vui lòng nhập số điện thoại.": "Please enter a phone number.",
"Trường dữ liệu này có mục nhập quá dài.": "This entry is too long.", "Trường dữ liệu có mục nhập quá ngắn.": "This entry is too short.",
# ---- about GG ----
"VỀ CHÚNG TÔI": "ABOUT US", "Trung Tâm Ngoại Ngữ GG": "GG Languages Academy", "là thành viên trực thuộc": "is a member of",
"Công ty Cổ phần Giáo dục Bền vững G&G": "G&G Sustainable Education Joint Stock Company",
", được thành lập với sứ mệnh mang đến giải pháp đào tạo ngoại ngữ thực chất, bài bản và cá nhân hóa. Lấy chất lượng giảng dạy cùng sự tiến bộ bền vững của học viên làm giá trị cốt lõi,":
 ", founded with the mission of providing practical, well-structured and personalised language training. With teaching quality and the lasting progress of its students as core values,",
"không ngừng đổi mới phương pháp sư phạm, kết hợp hài hòa giữa nền tảng học thuật vững chắc và tư duy ngôn ngữ hiện đại.": "continuously improves its teaching methods, combining a solid academic foundation with a modern approach to language.",
"Song hành cùng định hướng phát triển toàn diện của Công ty G&G với các lĩnh vực trọng tâm như Giáo dục Mầm non, Tiếng Anh trẻ em, Giáo dục STEM/STEAM và Tư vấn du học, Trung Tâm Ngoại Ngữ GG đóng vai trò mắt xích quan trọng, giúp thế hệ trẻ tự tin chinh phục các chứng chỉ quốc tế (":
 "G&G works in several key areas, including Early Childhood Education, English for Children, STEM/STEAM Education and Study Abroad Consultancy. As an important part of the company, GG Languages Academy helps young people to achieve international certificates with confidence (",
") cũng như mở rộng cánh cửa tri thức toàn cầu.": ") and opens the door to global knowledge.",
"SỨ MỆNH": "MISSION", "Trở thành đơn vị đào tạo ngoại ngữ uy tín và đồng hành lâu dài cùng học sinh – sinh viên.": "To become a trusted language training centre and a long-term partner for school and university students.",
"TẦM NHÌN": "VISION", "Mang đến môi trường học tiếng Anh hiện đại, hiệu quả và truyền cảm hứng.": "To provide a modern, effective and inspiring environment for learning English.",
"GIÁ TRỊ CỐT LÕI": "CORE VALUES", "Chất lượng – Tận tâm – Đổi mới – Phát triển toàn diện.": "Quality – Dedication – Innovation – Well-rounded development.",
"THÀNH VIÊN CÔNG TY G&G": "MEMBERS OF G&G", "Đội ngũ lãnh đạo và chuyên gia của Công ty Cổ phần Giáo dục Bền vững G&G": "The leaders and experts of G&G Sustainable Education Joint Stock Company",
"ThS. Bùi Ý Lan": "Bùi Ý Lan, Master's degree", "TS. Đinh Thị Đoan Hương": "Dr. Đinh Thị Đoan Hương", "TS. Phan Trần Thanh Trúc": "Dr. Phan Trần Thanh Trúc",
"ĐỘI NGŨ GIÁO VIÊN GG ACADEMY": "THE GG ACADEMY TEACHING TEAM",
"tự hào với đội ngũ giáo viên có trình độ, được đào tạo bài bản về chuyên môn lẫn kỹ năng sư phạm.": "is proud of its qualified teachers, who are well trained in both their subject and teaching skills.",
"100% giáo viên tại GG đạt trình độ": "100% of the teachers at GG have achieved",
", đều học chuyên ngành Sư phạm hoặc ngôn ngữ Anh với nghiệp vụ giảng dạy tốt.": ", studied Education or English Language at university, and have strong teaching skills.",
"Giám đốc Trung tâm Ngoại ngữ GG": "Director of GG Languages Academy", "Hơn 10 năm kinh nghiệm": "More than 10 years of experience", "giảng dạy và đào tạo IELTS": "in IELTS teaching and training",
"Thạc sĩ ngôn ngữ Anh": "Master's degree in English Language", "Thạc sĩ Giáo dục TESOL": "Master's degree in TESOL",
"KHOẢNH KHẮC GẮN KẾT CỦA THẦY VÀ TRÒ": "TEACHERS AND STUDENTS TOGETHER",
"Giáo viên tại GG Academy không chỉ giỏi chuyên môn, giàu kinh nghiệm mà còn luôn nhiệt huyết, sẵn sàng đồng hành, hỗ trợ học viên trong mọi hoạt động.": "Teachers at GG Academy are not only skilled and experienced but also enthusiastic, and they are always ready to support students in every activity.",
# ---- courses, student corner ----
"4 KHÓA HỌC TẠI GG ACADEMY": "4 COURSES AT GG ACADEMY", "BẢNG VÀNG HỌC VIÊN": "STUDENT HALL OF FAME", "FEEDBACK CỦA HỌC VIÊN VỀ GG": "WHAT STUDENTS SAY ABOUT GG",
# ---- course pages: shared ----
"TƯ VẤN LỘ TRÌNH": "GET COURSE ADVICE", "Đầu vào:": "Entry level:", "Đầu ra:": "Target:", "Đối tượng": "Who it is for", "Thời lượng": "Duration", "2h/ buổi": "2 hours per session", "1.5h/ buổi": "1.5 hours per session",
"48 buổi (6 tháng)": "48 sessions (6 months)", "32 buổi (4 tháng)": "32 sessions (4 months)", "Nội dung khóa học": "Course content", "Ngữ pháp:": "Grammar:", "Từ vựng:": "Vocabulary:", "Kỹ năng:": "Skills:",
"Mục tiêu cuối khoá": "Course goals", "Mục tiêu khóa học": "Course goals", "Thông tin khóa học": "Course information", "Thời gian": "Class time", "Sĩ số": "Class size", "5 – 7 học viên": "5 – 7 students", "10 – 12 học viên": "10 – 12 students", "Band điểm đầu ra": "Target band score",
# ---- IELTS ----
"KHÓA HỌC IELTS": "IELTS COURSES",
"Làm quen với định dạng bài thi IELTS, rèn luyện kỹ năng Nghe – Nói – Đọc – Viết trong bối cảnh học thuật": "Get to know the IELTS test format and develop Listening, Speaking, Reading and Writing skills in academic contexts",
"LỘ TRÌNH CHINH PHỤC IELTS 7.0+": "THE PATH TO IELTS 7.0+",
"Học sinh cấp 2 (THCS) và lớp 10-11 (THPT).": "Lower secondary students and students in Grades 10–11.",
"Những học viên có trình độ tiếng Anh cơ bản, cần xây dựng nền tảng vững chắc.": "Students with basic English who need to build a solid foundation.",
"Những học viên muốn làm quen với cấu trúc và dạng bài thi IELTS từ sớm.": "Students who want an early introduction to the structure and question types of the IELTS test.",
"Những học viên muốn cải thiện toàn diện các kỹ năng tiếng Anh (nghe, nói, đọc, viết).": "Students who want to improve all four English skills (listening, speaking, reading and writing).",
"Các thì, cấu trúc câu trong tiếng Anh học thuật.": "Tenses and sentence structures in academic English.",
"Các chủ đề từ vựng thông dụng, từ vựng liên quan đến các tình huống và bối cảnh học thuật.": "Common vocabulary topics and words for academic situations and contexts.",
"Luyện nghe các đoạn hội thoại, luyện nói các câu có cấu trúc dài, luyện đọc các đoạn văn ngắn.": "Listening to conversations, speaking in longer sentences and reading short passages.",
"🛩️ Xây dựng cấu trúc câu.": "🛩️ Building sentences.", "🛩️ Xây dựng cấu trúc đoạn văn.": "🛩️ Building paragraphs.", "🛩️ Xây dựng bài luận.": "🛩️ Building essays.",
"Xây dựng nền tảng ngữ pháp và từ vựng tiếng Anh vững chắc.": "Build a solid foundation in English grammar and vocabulary.",
"Phát triển các kỹ năng nghe, nói, đọc, viết cơ bản.": "Develop basic listening, speaking, reading and writing skills.",
"Làm quen với cấu trúc và dạng bài thi IELTS.": "Become familiar with the structure and question types of the IELTS test.",
"Tạo sự tự tin khi sử dụng tiếng Anh trong giao tiếp và học tập.": "Gain confidence in using English for communication and study.",
"Tạo tiền đề để học sinh tiếp tục lên các lớp IELTS ở trình độ cao hơn.": "Prepare students for higher-level IELTS classes.",
"Học sinh cấp 3 (THPT), sinh viên Cao đẳng, Đại học, người đi làm": "Upper secondary students, college and university students, and working professionals",
"Người học đã có nền tảng tiếng Anh tương đối tốt.": "Learners who already have a fairly good foundation in English.",
"Người học muốn cải thiện kỹ năng làm bài thi IELTS một cách toàn diện.": "Learners who want to improve all of their IELTS test skills.",
"Luyện tập chuyên sâu các dạng bài thi IELTS (nghe, nói, đọc, viết).": "Intensive practice of IELTS task types (listening, speaking, reading and writing).",
"Phát triển vốn từ vựng học thuật và từ vựng nâng cao.": "Development of academic and advanced vocabulary.",
"Ôn tập và áp dụng ngữ pháp nâng cao.": "Review and use of advanced grammar.",
"Luyện tập các bài thi thử và nhận phản hồi chi tiết.": "Mock tests with detailed feedback.",
"Phát triển các kỹ năng làm bài thi IELTS (nghe, nói, đọc, viết) một cách chuyên sâu.": "Develop IELTS test skills (listening, speaking, reading and writing) in depth.",
"Nâng cao vốn từ vựng và ngữ pháp cần thiết cho bài thi IELTS và tình huống thực tế.": "Expand the vocabulary and grammar needed for the IELTS test and real-life situations.",
"Luyện tập các chiến lược làm bài thi hiệu quả.": "Practise effective test strategies.", "Tăng cường sự tự tin khi làm bài thi IELTS.": "Become more confident when taking the IELTS test.",
"Trang bị kỹ năng giao tiếp, nghiên cứu phục vụ cho việc học tập và làm việc về sau.": "Gain communication and research skills for future study and work.",
# ---- TOEIC ----
"KHÓA HỌC TOEIC": "TOEIC COURSES", "KHÓA HỌC TOEIC 4 KỸ NĂNG": "FOUR-SKILL TOEIC COURSES",
"Rèn luyện toàn diện 4 kỹ năng Nghe – Nói – Đọc – Viết, bám sát cấu trúc đề thi TOEIC và nâng cao khả năng sử dụng tiếng Anh hiệu quả trong học tập, công việc.":
 "Develop all four skills – Listening, Speaking, Reading and Writing – in line with the TOEIC test format, and learn to use English effectively for study and work.",
"0 (mất gốc)": "0 (beginner)", "Học viên mất gốc tiếng Anh,": "Learners who need to start English again from the beginning",
"chưa nắm vững được kiến thức về Phát âm, Từ vựng và Ngữ pháp cơ bản.": "and have not yet mastered basic pronunciation, vocabulary and grammar.",
"Những bạn muốn bắt đầu để học TOEIC.": "Learners who want to start studying for TOEIC.",
"Hệ thống ngữ pháp trọng tâm": "Key grammar points", "Từ vựng giao tiếp & công việc": "Vocabulary for communication and work", "Nghe/ Đọc hiểu đoạn ngắn": "Listening to and reading short texts",
"Làm quen cấu trúc đề TOEIC": "Introduction to the TOEIC test format", "Xây dựng nền tảng tiếng Anh": "Build a foundation in English", "Làm quen với áp lực Nghe": "Get used to the pressure of the Listening test",
"Rèn luyện kỹ năng học Từ vựng hiệu quả": "Develop effective ways of learning vocabulary", "Các bạn đã học qua khoá": "Students who have completed", "Các bạn đã học qua khóa": "Students who have completed", "tại GG": "at GG",
"Học viên đã nắm vững ngữ pháp căn bản, đã học qua phát âm và có thể Nghe – Đọc ở mức cơ bản": "Learners who have mastered basic grammar, have studied pronunciation and can listen and read at a basic level",
"Nắm vững các điểm ngữ pháp chính hay gặp trong đề thi TOEIC": "Master the main grammar points that often appear in the TOEIC test", "Bổ sung vốn từ vựng TOEIC": "Expand TOEIC vocabulary",
"Cải thiện kỹ năng NGHE – ĐỌC thông qua các bài tập được thiết kế phù hợp với từng kỹ năng": "Improve LISTENING and READING through exercises designed for each skill",
"Luyện & cọ xát đề thi": "Practise with test papers", "Kỹ năng nghe hiểu Part 3, 4 trong TOEIC": "Listening skills for TOEIC Parts 3 and 4", "Kỹ năng xử lý Part 5, 6, 7 trong TOEIC": "Skills for TOEIC Parts 5, 6 and 7",
"Tối ưu hóa thời gian làm bài": "Make the best use of test time", ", đạt tổng điểm tối thiểu 650": "with a minimum total score of 650",
"Học viên đã nắm vững ngữ pháp căn bản, đã học qua phát âm và có thể Nghe – Đọc ở mức tốt": "Learners who have mastered basic grammar, have studied pronunciation and can listen and read well",
"Phát triển khả năng diễn đạt và lập luận rõ ràng, xây dựng bài Nói có hệ thống và logic.": "Learn to express and support ideas clearly and to give organised, logical Speaking answers.",
"Học cách xây dựng câu chuẩn, kỹ năng viết Email & Report": "Learn to write accurate sentences, emails and reports", "Nâng cấp vốn từ vựng chuyên sâu": "Expand specialised vocabulary", "Giải đề tổng hợp 4 Skills": "Practise full four-skill tests",
"Nắm vững kỹ năng xử lý hiệu quả 5 Phần Nói trong bài thi. Sửa phát âm & ngữ điệu.": "Master the 5 parts of the Speaking test. Correct pronunciation and intonation.",
"Phát triển ý tưởng và triển khai thành câu hoàn chỉnh, áp dụng các cấu trúc ngữ pháp và các thì thường gặp.": "Develop ideas into complete sentences, using common grammar structures and tenses.",
# ---- communication ----
"KHÓA TIẾNG ANH GIAO TIẾP": "ENGLISH COMMUNICATION COURSE",
"Nâng cao khả năng giao tiếp tiếng Anh thông qua các tình huống thực tế, phát triển sự tự tin và phản xạ sử dụng ngôn ngữ mỗi ngày.": "Improve English communication through real-life situations, and become more confident and natural in everyday English.",
"Học sinh, sinh viên và người đi làm muốn cải thiện khả năng giao tiếp tiếng Anh.": "School students, university students and working professionals who want to improve their spoken English.",
"Người mất gốc hoặc có nền tảng tiếng Anh nhưng thiếu tự tin khi giao tiếp.": "Beginners, and learners who know some English but lack confidence when speaking.",
"Người có nhu cầu sử dụng tiếng Anh trong học tập, công việc hoặc du lịch.": "People who need English for study, work or travel.",
"Phát âm chuẩn và luyện ngữ điệu tự nhiên.": "Accurate pronunciation and natural intonation.", "Từ vựng, ngữ pháp ứng dụng trong giao tiếp.": "Practical vocabulary and grammar for communication.",
"Luyện nghe và phản xạ qua các tình huống thực tế.": "Listening and quick responses in real-life situations.", "Thực hành hội thoại theo chủ đề cùng giáo viên và bạn học.": "Conversation practice by topic with teachers and classmates.",
"Rèn luyện kỹ năng thuyết trình, trao đổi và giao tiếp trong môi trường học tập, làm việc.": "Presentation, discussion and communication skills for study and work.",
"Xây dựng phản xạ giao tiếp tiếng Anh tự nhiên.": "Respond naturally in English conversations.", "Nâng cao khả năng phát âm, nghe hiểu và diễn đạt ý tưởng rõ ràng.": "Improve pronunciation and listening, and express ideas clearly.",
"Tự tin giao tiếp trong các tình huống học tập, công việc và cuộc sống hằng ngày.": "Communicate confidently in study, work and everyday situations.", "Phát triển đồng đều 4 kỹ năng Nghe – Nói – Đọc – Viết.": "Develop Listening, Speaking, Reading and Writing evenly.",
# ---- foundation ----
"KHÓA NỀN TẢNG": "FOUNDATION COURSE",
"Xây dựng nền tảng tiếng Anh vững chắc cho học viên mất gốc, hệ thống kiến thức căn bản ở 4 kỹ năng Nghe – Nói – Đọc – Viết": "Build a solid foundation for learners who need to start again, covering the basics of Listening, Speaking, Reading and Writing",
"Đầu vào điểm IELTS 0 – 3.0": "Entry level: IELTS 0 – 3.0", "chưa nắm vững được kiến thức về": "and have not yet mastered", "Phát âm, Từ vựng và Ngữ pháp cơ bản.": "basic pronunciation, vocabulary and grammar.",
"Hầu như không phản xạ nghe nói được bất kỳ câu nào.": "Learners who can hardly understand or respond in spoken English.", "Những bạn muốn bắt đầu lại từ đầu để học IELTS bài bản.": "Learners who want to start again from the beginning and study IELTS step by step.",
"Xây dựng nền tảng về Phát âm, ngữ pháp và từ vựng cơ bản.": "Build a foundation in basic pronunciation, grammar and vocabulary.", "Phát triển 4 kỹ năng ở mức cơ bản: nghe – nói – đọc – viết.": "Develop the four skills at a basic level: listening, speaking, reading and writing.",
"Làm quen bước đầu với tư duy học IELTS.": "Take the first steps in studying for IELTS.", "Tạo nền tảng vững chắc để học lên Pre-IELTS.": "Gain a solid foundation for the Pre-IELTS course.",
"Xây dựng lại gốc Ngữ pháp và Từ vựng": "Rebuilding basic grammar and vocabulary", "Chỉnh sửa phát âm.": "Pronunciation correction.",
"Làm quen với các Kỹ năng Nghe – Nói – Đọc – Viết ở mức độ vừa phải nhưng bám sát cấu trúc IELTS.": "Introduction to Listening, Speaking, Reading and Writing at a manageable level, following the IELTS format.",
# ---- labels read by screen readers ----
"Điều hướng trang web chính": "Main navigation", "Bật/tắt Menu": "Toggle menu", "Chuyển đổi Menu": "Toggle menu", "Nghe phát âm": "Listen to the pronunciation", "Từ trước": "Previous word", "Từ tiếp theo": "Next word",
"Lùi": "Back", "Tới": "Forward", "Form liên hệ": "Contact form", "Băng chuyền hình ảnh": "Image carousel",
# ---- browser tab titles ----
"GG Academy | Trung tâm IELTS & TOEIC tại Đà Nẵng": "GG Academy | IELTS & TOEIC Centre in Da Nang",
"VỀ GG - Trung tâm Ngoại ngữ GG": "About GG - GG Languages Academy", "KHÓA HỌC - Trung tâm Ngoại ngữ GG": "Courses - GG Languages Academy", "GÓC HỌC VIÊN - Trung tâm Ngoại ngữ GG": "Student Corner - GG Languages Academy",
"LIÊN HỆ - Trung tâm Ngoại ngữ GG": "Contact - GG Languages Academy", "IELTS - Trung tâm Ngoại ngữ GG": "IELTS - GG Languages Academy", "TOEIC - Trung tâm Ngoại ngữ GG": "TOEIC - GG Languages Academy",
"Tiếng Anh giao tiếp - Trung tâm Ngoại ngữ GG": "English Communication - GG Languages Academy", "Tiếng Anh nền tảng - Trung tâm Ngoại ngữ GG": "Foundation English - GG Languages Academy",
}
KEEP = {"Tam Kỳ", "Ngũ Hành Sơn", "GG1 · Tam Kỳ", "GG2 · Ngũ Hành Sơn", "Ms. Khánh Bình ·"}   # names stay as they are
CSS = """<style>
.gglang{display:inline-flex;flex:none;align-items:center;gap:7px;font-size:0}
.gglang button,.gglang button:focus,.gglang button:hover{all:unset;box-sizing:border-box;cursor:pointer;display:block;width:33px;height:22px;border-radius:5px;overflow:hidden;opacity:.5;box-shadow:0 1px 4px rgba(0,0,0,.35)}
.gglang button:hover{opacity:.9}
.gglang button[aria-pressed=true]{opacity:1;box-shadow:0 0 0 2px #fff,0 0 0 4px #1f7a5c}
.gglang button:focus-visible{outline:3px solid #1A5BD8;outline-offset:4px}
.gglang svg{display:block;width:100%;height:100%}
html.gg-en .mq .vi,html.gg-en .wo-vi,html.gg-en .wo-vn{display:none!important}
html.gg-en .mq .en{font-weight:700!important;opacity:1!important}
@media(max-width:1024px){.hdr .gglang{margin-left:auto}}
html:has(.gglang) .ggs .in{max-width:1380px}html:has(.gglang) .ggs .nv a{white-space:nowrap}
@media(max-width:1420px){html:has(.gglang) .ggs .idp{display:none}}
@media(min-width:1025px) and (max-width:1220px){html:has(.gglang) .hdr .nav,html:has(.gglang) .ggs .idp{display:none!important}html:has(.gglang) .hdr .burger{display:block!important}html:has(.gglang) .hdr .lock{margin-left:auto;flex:none}html:has(.gglang) .ggs .in{gap:14px!important}html:has(.gglang) .ggs .nv{gap:13px!important;font-size:13.5px!important}}
@media(max-width:760px){html:has(.gglang) .hdr{gap:8px!important}html:has(.gglang) .hdr .lgg{display:none!important}html:has(.gglang) .hdr .lock{flex:none;margin-left:auto}html:has(.gglang) .hdr .lrow{padding:6px 8px!important;gap:6px!important}
 html:has(.gglang) .hdr .lsp{border-left:0!important;padding:0 6px 0 0!important}html:has(.gglang) .hdr .gglang{margin-left:0}html:has(.gglang) .ggs .in{gap:8px!important}
 .gglang button,.gglang button:focus,.gglang button:hover{width:28px;height:20px}}
@media(max-width:385px){html:has(.gglang) .hdr .lock{zoom:.58}html:has(.gglang) .hdr .burger{padding:4px 2px}}
</style>"""
JS = r"""<script>(function(){
if(/^\/kien-thuc-quan-trong(\/|$)/.test(location.pathname)||window.ggLang)return;   // lessons stay Vietnamese
var T=@@T@@,K='gg_lang',H=document.documentElement,en=false,ob=null,undo=[],S='input[type=submit]';
function get(){try{return localStorage.getItem(K)}catch(e){return null}}
function put(v){try{localStorage.setItem(K,v)}catch(e){}}
function tr(s){var k=s.replace(/\s+/g,' ').trim();if(!k)return null;
 if(Object.prototype.hasOwnProperty.call(T,k))return s.match(/^\s*/)[0]+T[k]+s.match(/\s*$/)[0];
 var m=/^Hôm nay · (.+)$/.exec(k);if(m)return 'Today · '+m[1];
 m=/^(\d+) trên (\d+)$/.exec(k);return m?m[1]+' of '+m[2]:null}
function text(n){var p=n.parentNode;if(!p||/^(SCRIPT|STYLE|NOSCRIPT|TEXTAREA)$/.test(p.nodeName))return;
 var o=n.nodeValue,v=tr(o);if(v!==null&&v!==o){
  if(p.nodeName==='OPTION'&&!p.hasAttribute('value'))p.setAttribute('value',o.trim());   // GG still receives the Vietnamese answer
  n.nodeValue=v;undo.push(function(){if(n.nodeValue===v)n.nodeValue=o})}}
function attr(e,a){var o=e.getAttribute(a),v=o&&tr(o);if(v&&v!==o){e.setAttribute(a,v);undo.push(function(){if(e.getAttribute(a)===v)e.setAttribute(a,o)})}}
function el(e){['placeholder','aria-label'].forEach(function(a){if(e.hasAttribute(a))attr(e,a)});if(e.title&&e.nodeName!=='IMG')attr(e,'title');
 if(e.matches(S)){var o=e.value,v=tr(o);if(v&&v!==o){e.value=v;undo.push(function(){e.value=o})}}}
function walk(r){if(r.nodeType===3)return text(r);if(r.nodeType!==1||/^(SCRIPT|STYLE|NOSCRIPT)$/.test(r.nodeName))return;el(r);
 var w=document.createTreeWalker(r,5),n,a=[];while(n=w.nextNode())a.push(n);a.forEach(function(x){x.nodeType===3?text(x):el(x)})}
function title(){var o=document.title,v=tr(o);if(v&&v!==o){document.title=v;undo.push(function(){document.title=o})}}
function marks(){document.querySelectorAll('.gglang button').forEach(function(b){b.setAttribute('aria-pressed',String((b.dataset.l==='en')===en))})}
function set(on){if(on===en)return marks();en=on;H.classList.toggle('gg-en',on);H.lang=on?'en':'vi';
 if(on){walk(document.body);title();ob=new MutationObserver(function(ms){ms.forEach(function(m){if(m.type==='characterData')text(m.target);else m.addedNodes.forEach(walk)})});
  ob.observe(document.body,{childList:true,subtree:true,characterData:true})}
 else{if(ob)ob.disconnect();ob=null;while(undo.length)undo.pop()()}marks()}
function button(){var d=document.createElement('div');d.className='gglang';d.setAttribute('role','group');d.setAttribute('aria-label','Language');
 [['vi','<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#DA251D"/><path fill="#FF0" d="M15 4l1.35 4.15h4.36l-3.53 2.56 1.35 4.15L15 12.29l-3.53 2.57 1.35-4.15-3.53-2.56h4.36z"/></svg>','Tiếng Việt'],['en','<svg viewBox="0 0 60 40" aria-hidden="true"><rect width="60" height="40" fill="#012169"/><path d="M0 0l60 40M60 0L0 40" stroke="#fff" stroke-width="8"/><path d="M0 0l60 40M60 0L0 40" stroke="#C8102E" stroke-width="3"/><path d="M30 0v40M0 20h60" stroke="#fff" stroke-width="13"/><path d="M30 0v40M0 20h60" stroke="#C8102E" stroke-width="8"/></svg>','English']].forEach(function(x){var b=document.createElement('button');b.type='button';b.innerHTML=x[1];b.setAttribute('aria-label',x[2]);b.dataset.l=x[0];b.lang=x[0];b.title=x[2];
  b.onclick=function(e){e.stopPropagation();put(x[0]);set(x[0]==='en')};d.appendChild(b)});return d}
document.querySelectorAll('.hdr .burger,.ggs .bg').forEach(function(b){b.before(button())});
window.ggLang=set;set(get()==='en');marks();
document.addEventListener('DOMContentLoaded',function(){if(en)title()});
})();</script>"""
LANG = CSS + JS.replace("@@T@@", json.dumps(T, ensure_ascii=False).replace("</", "<\\/"))

VN = re.compile("[ăâđêôơưàảãáạằẳẵắặầẩẫấậèẻẽéẹềểễếệìỉĩíịòỏõóọồổỗốộờởỡớợùủũúụừửữứựỳỷỹýỵ]", re.I)
def missing(html):
    """Vietnamese texts on a page that have no English (names in KEEP and Mr./Ms. names excepted)."""
    from html.parser import HTMLParser
    out = []
    class P(HTMLParser):
        sk = 0; vi = []
        def handle_starttag(s, t, a):
            d = dict(a)
            if t in ("script", "style", "noscript"): s.sk += 1
            s.hide = t == "span" and "vi" == d.get("class")
            for k in ("placeholder", "aria-label") + (("value",) if d.get("type") == "submit" else ()):
                if d.get(k): s.chk(d[k])
        def handle_endtag(s, t):
            s.hide = False
            if t in ("script", "style", "noscript"): s.sk -= 1
        hide = False
        def chk(s, v):
            v = " ".join(v.split())
            if VN.search(v) and v not in T and v not in KEEP and not re.match(r"(Ms|Mr|Mrs)\. |\d+ trên \d+$", v): out.append(v)
        def handle_data(s, d):
            if not s.sk and not s.hide: s.chk(d)
    P().feed(html[html.find("<body"):]); return list(dict.fromkeys(out))
if __name__ == "__main__":
    import urllib.request
    for i, p in PAGES.items():
        h = urllib.request.urlopen(urllib.request.Request("https://ggacademy.edu.vn/" + p, headers={"User-Agent": "Mozilla/5.0"}), timeout=90).read().decode()
        print(i, "/" + p, missing(h) or "ok")
