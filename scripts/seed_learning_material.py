"""Original Vietnamese lessons, quizzes and retrieval snippets for VivaCode."""
from __future__ import annotations

from seed_curriculum import CHAPTER_TITLES, EXERCISES, write_json

LESSONS: list[dict] = []
QUIZZES: list[dict] = []


def lesson(number, title, chapter, summary, explanation, example, mistakes,
           exercise_numbers, source_url, questions):
    lesson_id = f"lesson-py-{number:03d}"
    chapter_name = f"Chương {chapter}: {CHAPTER_TITLES[chapter - 1]}"
    lesson_exercises = [f"ex-py-{n:03d}" for n in exercise_numbers]
    content = (
        f"# {title}\n\n{summary}\n\n## Kiến thức cần nắm\n\n{explanation}\n\n"
        f"## Thử và quan sát\n\n```python\n{example.strip()}\n```\n\n"
        f"Hãy dự đoán kết quả trước khi nhấn Chạy. Sau đó thay một giá trị đầu vào "
        f"và giải thích vì sao kết quả thay đổi.\n\n## Lỗi thường gặp\n\n{mistakes}\n\n"
        f"## Tự kiểm tra\n\n1. Giải thích chương trình bằng lời của bạn.\n"
        f"2. Chọn một dữ liệu thông thường và một ca biên, rồi kiểm tra bằng tay.\n"
        f"3. Làm quiz, sau đó mở bài tập liên quan để áp dụng kiến thức.\n\n"
        f"## Luyện tập\n\n" + "\n".join(
            f"- {next(e['title'] for e in EXERCISES if e['id'] == eid)} ({eid})"
            for eid in lesson_exercises
        ) + f"\n\n## Đọc thêm\n\n[Tài liệu Python chính thức]({source_url})\n"
    )
    LESSONS.append({
        "id": lesson_id, "title": title, "chapter": chapter_name,
        "chapter_id": f"ch-{chapter:02d}", "order": number,
        "summary": summary, "content": content, "duration_minutes": 12,
        "exercise_ids": lesson_exercises, "source_url": source_url,
        "source_title": "Python documentation", "version": 1,
    })
    QUIZZES.append({
        "id": f"quiz-py-{number:03d}", "lesson_id": lesson_id,
        "title": f"Tự kiểm tra: {title}", "version": 1,
        "questions": [
            {"id": f"q-py-{number:03d}-{i + 1}", "prompt": prompt,
             "question": prompt, "options": options, "correct_index": answer,
             "explanation": explanation}
            for i, (prompt, options, answer, explanation) in enumerate(questions)
        ],
    })


lesson(1, "Biến, số và dữ liệu vào ra", 1,
       "Đọc dữ liệu, chuyển kiểu và in đúng định dạng để chương trình có thể được kiểm thử tự động.",
       "Một biến gắn tên với một giá trị. Python phân biệt số nguyên int với chuỗi str: "
       "phép cộng hai số khác với việc nối hai chuỗi. input() đọc một dòng và trả về "
       "chuỗi, không gồm ký tự xuống dòng cuối. int() chuyển chuỗi số nguyên hợp lệ "
       "thành int; nếu chuyển không được, Python báo ValueError.\n\n"
       "Để đọc nhiều số trên một dòng, dùng split() tách theo khoảng trắng rồi đổi "
       "từng thành phần sang int. print() mặc định chèn dấu cách giữa các đối số và "
       "xuống dòng cuối. Trong bài chấm tự động, không thêm lời nhắc như 'Nhập số:' "
       "vào input(), vì lời nhắc cũng xuất hiện trong stdout. Số nguyên Python có "
       "thể biểu diễn giá trị lớn, nhưng thời gian và bộ nhớ vẫn có giới hạn.",
       'raw = "12 7"\na, b = map(int, raw.split())\nprint(a - b)  # 5\nprint("12" + "7")  # 127',
       "- Quên int() khiến hai chuỗi được nối thay vì cộng.\n"
       "- Dùng dấu phẩy trong dữ liệu khi đề yêu cầu dấu cách.\n"
       "- In thêm nhãn làm output khác với định dạng của bài.",
       [13, 14], "https://docs.python.org/3/library/functions.html#input", [
           ("input() trả về kiểu dữ liệu nào?", ["int", "str", "float", "bool"], 1,
            "input đọc một dòng dưới dạng str; việc chuyển sang số do chương trình thực hiện."),
           ('Kết quả của int("12") + int("7") là gì?', ["127", "5", "19", "Lỗi cú pháp"], 2,
            "Hai chuỗi được chuyển thành số nguyên trước phép cộng, nên kết quả là 19."),
           ("Đâu là cách đọc hai số nguyên cách nhau bởi khoảng trắng?",
            ['a, b = input()', 'a, b = map(int, input().split())', 'a, b = int(input())', 'a, b = print(input())'], 1,
            "split tách chuỗi thành hai thành phần; map áp dụng int cho từng thành phần."),
       ])

lesson(2, "Chuỗi, chỉ số và phép cắt", 1,
       "Hiểu chuỗi bất biến, truy cập ký tự và duyệt văn bản mà không làm mất dữ liệu.",
       "Chuỗi str là dãy ký tự có thứ tự. Chỉ số đầu là 0, chỉ số -1 chỉ ký tự cuối. "
       "Truy cập một chỉ số ngoài phạm vi gây IndexError; riêng phép cắt không lỗi "
       "chỉ vì cận vượt độ dài. Cú pháp s[start:stop:step] lấy các vị trí từ start "
       "đến trước stop. Bước âm cho phép duyệt ngược.\n\n"
       "Chuỗi bất biến: không thể gán trực tiếp s[0] = 'A'. Các phương thức như lower() "
       "trả về chuỗi mới. Chỉ chuẩn hóa hoa thường nếu đề cho phép. strip() bỏ khoảng "
       "trắng ở hai đầu; nó hữu ích cho nhiều tác vụ nhưng sẽ làm sai bài yêu cầu "
       "giữ nguyên dấu cách. Khi đếm ký tự thuộc một nhóm, có thể duyệt từng ký tự "
       "và dùng toán tử in để kiểm tra thành viên.",
       'text = "Code"\nprint(text[0], text[-1])  # C e\nprint(text[1:3])  # od\nprint(text.lower())  # code\nprint(text)  # Code',
       "- Nhầm cận stop là vị trí được lấy.\n- Quên chuỗi có thể rỗng nên truy cập s[0] bị lỗi.\n"
       "- strip() dữ liệu dù đề yêu cầu giữ nguyên dấu cách.",
       [4, 16], "https://docs.python.org/3/tutorial/introduction.html#strings", [
           ('Giá trị của "Python"[1:4] là gì?', ["Pyt", "yth", "ytho", "tho"], 1,
            "Các chỉ số 1, 2, 3 được lấy; chỉ số 4 không được lấy."),
           ("Thao tác nào tạo chuỗi mới thay vì sửa ký tự tại chỗ?",
            ['s[0] = "A"', 's.append("A")', 's.lower()', 'del s[0]'], 2,
            "str bất biến; lower trả về một chuỗi với các chữ được chuyển thành chữ thường."),
           ('Giá trị của len("a b") là bao nhiêu?', ["1", "2", "3", "4"], 2,
            "Dấu cách là một ký tự, nên chuỗi có ba ký tự."),
       ])

lesson(3, "Điều kiện và phạm vi lặp", 2,
       "Dùng if, for và range để chọn nhánh và xử lý một dãy giá trị hữu hạn.",
       "Câu lệnh if chọn khối khi điều kiện đúng; elif chỉ được xét nếu các nhánh "
       "trước không chạy; else xử lý phần còn lại. Dùng == để so sánh, = để gán. "
       "Sau if, elif, else và for cần dấu hai chấm, phần thân phải thụt lề nhất quán.\n\n"
       "Vòng for duyệt từng phần tử của một đối tượng có thể lặp. range(start, stop) "
       "bao gồm start nhưng không bao gồm stop. Vì vậy cần xác định rõ số cuối có "
       "được lấy hay không trước khi viết cận. Nếu dãy rỗng, thân vòng lặp không chạy. "
       "Một biến tích lũy phải được khởi tạo trước vòng lặp: tổng thường bắt đầu "
       "từ 0, tích thường bắt đầu từ 1. Nên lập bảng các giá trị ở từng lượt cho "
       "một đầu vào nhỏ để tìm lỗi lệch một đơn vị.",
       'total = 0\nfor value in range(2, 7):\n    if value % 2 == 0:\n        total += value\nprint(total)  # 12',
       "- Quên dấu : hoặc thụt lề không đúng.\n- Dùng range(1, n) khi cần lấy cả n.\n"
       "- Khởi tạo lại biến tổng trong thân vòng lặp.",
       [1, 15], "https://docs.python.org/3/tutorial/controlflow.html#for-statements", [
           ("range(2, 5) tạo những giá trị nào?", ["2 3 4", "2 3 4 5", "1 2 3 4", "3 4 5"], 0,
            "Cận dừng 5 không được lấy."),
           ("Giá trị khởi tạo phù hợp để cộng dồn một tổng là gì?", ["1", "0", "-1", "None"], 1,
            "0 là phần tử trung hòa của phép cộng."),
           ("Dấu dùng để so sánh bằng trong điều kiện là gì?", ["=", ":=", "==", "=>"], 2,
            "== so sánh hai giá trị; = thực hiện phép gán."),
       ])

lesson(4, "While, điều kiện dừng và ca biên", 2,
       "Kiểm soát tiến triển của vòng lặp và kiểm tra những dữ liệu dễ bị bỏ sót.",
       "while kiểm tra điều kiện trước mỗi lượt và chạy khi điều kiện còn đúng. "
       "Cần chứng minh sau mỗi lượt trạng thái tiến gần đến lúc dừng. Nếu biến "
       "điều khiển không thay đổi, vòng lặp có thể chạy vô hạn. break kết thúc "
       "vòng lặp gần nhất; continue bỏ phần thân còn lại để chuyển sang lượt sau.\n\n"
       "Ca biên gồm dữ liệu nhỏ nhất, rỗng, bằng 0, âm hoặc nằm đúng ngưỡng. "
       "Ví dụ, 0! bằng 1 vì không có phép nhân nào làm thay đổi giá trị khởi đầu; "
       "số nguyên tố phải lớn hơn 1. Với phép thử ước số, nếu một số có ước lớn "
       "hơn căn bậc hai thì ước còn lại nhỏ hơn căn đó. Không bỏ sót ước đúng bằng "
       "căn ở trường hợp số chính phương. Thử một ca biên thường giúp tìm sai "
       "định nghĩa nhanh hơn việc thêm nhiều dữ liệu thông thường.",
       'remaining = 20\nsteps = 0\nwhile remaining > 1:\n    remaining //= 2\n    steps += 1\nprint(remaining, steps)  # 1 4',
       "- continue chạy trước câu cập nhật khiến while không tiến triển.\n"
       "- Bỏ qua N = 0 hoặc N = 1.\n- Chỉ thử ước nhỏ hơn căn, bỏ sót số chính phương.",
       [2, 3], "https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements", [
           ("break tác động thế nào?", ["Dừng toàn bộ máy chủ", "Thoát vòng lặp gần nhất", "Bỏ một câu lệnh", "Khởi động lại vòng lặp"], 1,
            "break kết thúc vòng lặp chứa nó gần nhất."),
           ("Ca nào cần xét riêng trước khi kiểm tra số nguyên tố?", ["N < 2", "N > 2", "N lẻ", "N = 3"], 0,
            "Số nguyên tố theo định nghĩa phải lớn hơn 1."),
           ("Quy ước giá trị 0! là gì?", ["0", "Không xác định", "-1", "1"], 3,
            "Tích rỗng có giá trị 1; đây cũng là giá trị khởi tạo của phép nhân dồn."),
       ])

lesson(5, "Hàm, return và module chuẩn", 3,
       "Tách tính toán khỏi nhập xuất để kiểm tra từng phần và tái sử dụng hàm.",
       "def định nghĩa một hàm; các tham số nhận đối số ở lúc gọi. return gửi "
       "kết quả về nơi gọi và kết thúc lượt thực thi hàm. Nếu không có return, "
       "hàm trả None. print chỉ xuất thông tin, không thay thế giá trị trả về. "
       "Một hàm tính toán thuần giúp thử nhiều dữ liệu mà không phải nhập lại.\n\n"
       "Biến gán trong hàm thường thuộc phạm vi cục bộ. Tránh phụ thuộc vào biến "
       "toàn cục khi có thể truyền tham số rõ ràng. import cho phép dùng module "
       "thư viện chuẩn như math, json, csv. Chỉ import thứ cần dùng; module tự "
       "viết trùng tên với thư viện chuẩn có thể gây nhầm lẫn. Thuật toán Euclid "
       "và Fibonacci dạng lặp là ví dụ cập nhật trạng thái nhỏ gọn, cần xác định "
       "rõ dữ liệu trước và sau mỗi bước.",
       'from math import isqrt\n\ndef square(value):\n    return value * value\n\nanswer = square(7)\nprint(answer, isqrt(50))  # 49 7',
       "- Chỉ print trong hàm nhưng bên ngoài lại cần giá trị để tính tiếp.\n"
       "- Viết return quá sớm trong vòng lặp.\n- Gán trùng tên hàm hoặc module bằng một biến.",
       [8, 17], "https://docs.python.org/3/tutorial/controlflow.html#defining-functions", [
           ("Hàm không có return tường minh trả về gì?", ["0", "Chuỗi rỗng", "None", "True"], 2,
            "Python trả None khi thực thi hết thân hàm mà không gặp return có giá trị."),
           ("Câu nào đưa kết quả từ hàm về nơi gọi?", ["print(result)", "return result", "input(result)", "import result"], 1,
            "return gửi giá trị về biểu thức gọi hàm; print chỉ tạo đầu ra."),
           ("Để dùng math.gcd theo tên đầy đủ, cần câu lệnh nào?", ["import math", "open math", "def math", "class gcd"], 0,
            "import math đưa module math vào phạm vi tên hiện tại."),
       ])

lesson(6, "Thiết kế thuật toán và tìm kiếm", 3,
       "Nhận diện tiền điều kiện, độ phức tạp và cách kiểm tra một thuật toán.",
       "Một thuật toán cần nêu rõ đầu vào, đầu ra và tiền điều kiện. Tìm kiếm nhị "
       "phân cần dữ liệu đã sắp xếp. Mỗi lượt chọn giữa khoảng tìm kiếm rồi loại "
       "một phần không thể chứa đáp án. Nếu cần vị trí đầu tiên, tìm thấy mục tiêu "
       "chưa đủ để dừng vì bên trái có thể còn phần tử bằng nó.\n\n"
       "Độ phức tạp mô tả mức tăng công việc khi dữ liệu lớn hơn. Hai vòng lặp "
       "lồng chạy theo N thường có chi phí bậc N²; giảm nửa khoảng sau mỗi lượt "
       "dẫn đến số lượt bậc log N. Đúng kết quả vẫn là điều kiện đầu tiên: tự lập "
       "ca không có đáp án, đáp án ở hai đầu, toàn phần tử trùng và danh sách rỗng. "
       "Bộ chấm I/O xác nhận hành vi trên test; nó không tự chứng minh độ phức tạp "
       "hay bắt buộc bạn đã dùng đúng một thuật toán nếu đề không có luật riêng.",
       'values = [2, 4, 4, 9]\nleft, right = 0, len(values) - 1\nmid = (left + right) // 2\nprint(mid, values[mid])  # 1 4\nprint(sorted([9, 2, 4]))  # [2, 4, 9]',
       "- Tìm nhị phân trên danh sách chưa sắp xếp.\n- Cập nhật cận vẫn chứa mid nên không tiến triển.\n"
       "- Dừng tại một vị trí bất kỳ dù đề cần lần xuất hiện đầu tiên.",
       [6, 11], "https://docs.python.org/3/library/bisect.html", [
           ("Tiền điều kiện chính của tìm kiếm nhị phân thông thường là gì?", ["Số phần tử lẻ", "Dữ liệu đã sắp xếp", "Toàn số dương", "Không có phần tử trùng"], 1,
            "Tính có thứ tự cho phép loại một nửa khoảng tìm kiếm."),
           ("Khi cần vị trí đầu tiên và đã tìm thấy X, nên làm gì?", ["Luôn dừng ngay", "Xóa danh sách", "Ghi nhận rồi tiếp tục xét bên trái", "Chỉ xét bên phải"], 2,
            "Các bản sao của X có thể nằm bên trái vị trí vừa tìm được."),
           ("Hai vòng lặp N lượt lồng nhau thường thực hiện khoảng bao nhiêu bước?", ["N²", "log N", "1", "N / 2"], 0,
            "Mỗi lượt vòng ngoài thực hiện N lượt vòng trong, tạo khoảng N × N bước."),
       ])

lesson(7, "List, tuple và quản lý thứ tự", 4,
       "Lựa chọn cấu trúc có thứ tự và phân biệt việc sửa dữ liệu với tạo bản sao.",
       "List chứa các phần tử theo thứ tự và có thể thay đổi. append thêm một phần "
       "tử ở cuối, pop lấy và loại một phần tử. Tuple có thứ tự nhưng không cho "
       "gán lại phần tử trực tiếp. len trả về số phần tử, không phải chỉ số cuối; "
       "chỉ số cuối của list không rỗng là len(values) - 1.\n\n"
       "Phép gán b = a làm hai tên cùng trỏ tới một list, không tạo bản sao. "
       "a.copy() hoặc a[:] tạo bản sao nông phù hợp với list số nguyên. Khi cần "
       "tìm phần tử lớn nhất, khởi tạo ứng viên từ phần tử đầu giúp xử lý số âm. "
       "Khi loại trùng mà giữ thứ tự, kết hợp list kết quả và set đã gặp sẽ "
       "giữ đúng lần xuất hiện đầu tiên. Chuyển thẳng sang set rồi in không "
       "đảm bảo thứ tự theo đề.",
       'values = [4, -1, 7]\ncopy = values.copy()\ncopy.append(9)\nprint(values)  # [4, -1, 7]\nprint(copy[-1])  # 9',
       "- Khởi tạo max bằng 0 dù danh sách toàn số âm.\n- Tưởng b = a là sao chép list.\n"
       "- Dùng set làm kết quả dù đề yêu cầu giữ thứ tự.",
       [5, 18], "https://docs.python.org/3/tutorial/datastructures.html#more-on-lists", [
           ("Cách nào tạo bản sao nông của list a?", ["b = a", "b = a.copy()", "b = len(a)", "b = a.append(0)"], 1,
            "copy tạo list mới; b = a chỉ thêm tên tham chiếu tới cùng đối tượng."),
           ("Ứng viên ban đầu hợp lý để tìm max của list không rỗng là gì?", ["Luôn bằng 0", "Luôn bằng 1", "Phần tử đầu tiên", "Độ dài list"], 2,
            "Phần tử đầu luôn thuộc dữ liệu, kể cả khi mọi giá trị đều âm."),
           ("Cấu trúc nào phù hợp để vừa loại trùng vừa giữ thứ tự lần đầu?", ["Chỉ set rồi in tùy thứ tự", "List kết quả và set đã gặp", "Chỉ đếm độ dài", "Sắp xếp giảm dần"], 1,
            "Set giúp kiểm tra đã gặp; list giữ thứ tự thêm phần tử."),
       ])

lesson(8, "Dictionary, set và bài toán tần suất", 4,
       "Gom nhóm, đếm và xử lý hòa kết quả bằng khóa rõ ràng.",
       "Dictionary ánh xạ mỗi khóa tới một giá trị. d[key] cần khóa tồn tại, còn "
       "d.get(key, default) trả mặc định nếu thiếu. Việc cập nhật d[key] = value "
       "thêm khóa mới hoặc thay giá trị cũ. Set chỉ lưu phần tử duy nhất và hỗ "
       "trợ kiểm tra thành viên, không lưu một bộ đếm riêng cho mỗi phần tử.\n\n"
       "Để đếm tần suất, duyệt dữ liệu và cộng 1 vào giá trị ứng với khóa. Xác "
       "định trước chính sách chuẩn hóa: đếm từ không phân biệt hoa thường thì "
       "lower trước khi split. Khi in kết quả theo chữ cái, dùng sorted cho các "
       "khóa. Nếu chọn một kết quả tốt nhất, phải đọc đầy đủ điều kiện hòa; "
       "khóa (-tần_suất, từ) sắp xếp tần suất giảm nhưng từ tăng. Chuỗi hoặc "
       "danh sách rỗng cần được xử lý trước thao tác chọn phần tử tốt nhất.",
       'counts = {}\nfor word in ["red", "blue", "red"]:\n    counts[word] = counts.get(word, 0) + 1\nfor word in sorted(counts):\n    print(word, counts[word])',
       "- Dùng d[key] += 1 khi khóa chưa tồn tại.\n- Quên chuẩn hóa hoa thường theo đề.\n"
       "- Chỉ xét tần suất mà bỏ điều kiện phá hòa.",
       [7, 19], "https://docs.python.org/3/tutorial/datastructures.html#dictionaries", [
           ('Giá trị của {}.get("x", 0) là gì?', ["KeyError", "None", "0", '"x"'], 2,
            "Khóa x không tồn tại, get trả giá trị mặc định 0."),
           ("Để in khóa dictionary theo thứ tự tăng, dùng gì?", ["sorted(d)", "d.clear()", "d.popitem()", "len(d)"], 0,
            "sorted(d) trả một danh sách khóa đã sắp xếp."),
           ("Nếu hai từ cùng tần suất, đề chọn từ nhỏ hơn từ điển, cặp nào được ưu tiên?", ["zoo thay apple", "apple thay zoo", "Từ xuất hiện sau", "Không thể xác định"], 1,
            "apple đứng trước zoo trong thứ tự từ điển."),
       ])

lesson(9, "Văn bản, stdin và ngoại lệ", 5,
       "Đọc nhiều dòng chính xác và xử lý các lỗi chuyển kiểu có chủ đích.",
       "stdin là luồng dữ liệu vào chuẩn. input đọc một dòng và bỏ dấu xuống dòng "
       "cuối, nhưng giữ dấu cách còn lại. Khi đề cho N dòng, đọc đúng N lần giúp "
       "giữ cả các dòng rỗng. Với dữ liệu văn bản, số ký tự len(line) khác số từ "
       "len(line.split()). Nếu cần đọc tệp trong chương trình riêng, with open "
       "cùng encoding='utf-8' giúp quản lý đóng tệp; bài lab hiện truyền dữ liệu "
       "qua stdin nên không cần tạo input.txt.\n\n"
       "try chứa thao tác có thể gây lỗi; except chọn loại lỗi cần xử lý. "
       "ValueError thường gặp khi chuyển chuỗi không hợp lệ sang số, còn "
       "ZeroDivisionError xảy ra khi chia số cho 0. Bắt đúng loại lỗi giữ được "
       "khả năng phát hiện lỗi lập trình khác. Với phép chia nhiều đầu vào, "
       "đọc đủ dữ liệu rồi chuyển kiểu để chính sách ưu tiên lỗi được rõ ràng.",
       'line = "  learn Python  "\nprint(len(line), len(line.split()))  # 16 2\ntry:\n    value = int("abc")\nexcept ValueError:\n    print("Dữ liệu chưa hợp lệ")',
       "- strip trước khi đếm ký tự làm mất dấu cách.\n- Bỏ dòng rỗng dù nó là dữ liệu.\n"
       "- except: quá rộng khiến lỗi không liên quan cũng bị che giấu.",
       [9, 10], "https://docs.python.org/3/tutorial/errors.html#handling-exceptions", [
           ("int('abc') gây loại lỗi nào?", ["IndexError", "ValueError", "KeyError", "Không có lỗi"], 1,
            "Chuỗi abc không biểu diễn số nguyên hợp lệ, nên int báo ValueError."),
           ('len(" a ") và len(" a ".split()) lần lượt là gì?', ["1 và 1", "3 và 3", "3 và 1", "1 và 3"], 2,
            "Chuỗi có ba ký tự gồm hai dấu cách; split chỉ tạo một từ."),
           ("Cách nào đọc đúng N dòng và giữ cả dòng rỗng?", ["Chỉ đọc đến dòng khác rỗng", "Lặp N lần gọi input()", "Bỏ mọi dòng rỗng", "Chỉ gọi input() một lần"], 1,
            "Số dòng do N quy định, dòng rỗng vẫn là một dòng cần đọc."),
       ])

lesson(10, "Dữ liệu có cấu trúc: JSON và CSV", 5,
       "Dùng parser chuẩn để chuyển văn bản thành bản ghi, tránh tự tách sai định dạng.",
       "JSON biểu diễn object, array, string, number, boolean và null. json.loads "
       "chuyển một chuỗi JSON sang đối tượng Python; array thành list, object "
       "thành dict. JSON dùng dấu ngoặc kép cho chuỗi và có true, false, null, "
       "khác cách viết biểu thức Python. Không dùng eval để đọc dữ liệu.\n\n"
       "CSV chứa các bản ghi với quy tắc đặt dấu ngoặc kép; dấu phẩy trong một "
       "tên hàng không phải ranh giới cột khi trường đã được bao đúng cách. "
       "csv.DictReader dùng dòng tiêu đề làm khóa và trả mỗi bản ghi là dict. "
       "Các ô CSV ban đầu vẫn là chuỗi, nên phải chuyển số trước khi tính. "
       "Bảng chỉ có tiêu đề là dữ liệu rỗng hợp lệ; tổng khi đó bằng 0. "
       "Với lab một tệp, đọc CSV trực tiếp từ sys.stdin và in báo cáo qua stdout.",
       'import json\nimport csv\nimport io\n\nrecord = json.loads(\'{"count": 3, "active": true}\')\nprint(record["count"])\nrows = csv.DictReader(io.StringIO(\'name,count\\n"Red, pen",2\\n\'))\nfor row in rows:\n    print(row["name"], int(row["count"]))',
       "- Dùng eval cho dữ liệu đầu vào.\n- split(',') làm vỡ trường CSV có dấu phẩy.\n"
       "- Nhân hai ô CSV khi cả hai vẫn là chuỗi.",
       [20, 21], "https://docs.python.org/3/library/json.html", [
           ("Hàm nào đọc một chuỗi JSON?", ["json.loads", "json.dumps", "eval", "csv.writer"], 0,
            "loads phân tích chuỗi JSON; dumps thực hiện chiều ngược lại."),
           ("Vì sao không nên chỉ split(',') để đọc CSV?", ["CSV không có dòng", "Trường được đặt ngoặc kép có thể chứa dấu phẩy", "Mọi CSV đều là JSON", "split luôn trả số"], 1,
            "Parser CSV hiểu dấu phân cách bên trong trường có ngoặc kép."),
           ("Kiểu dữ liệu thông thường của ô quantity do csv.DictReader trả về là gì?", ["int", "float", "str", "set"], 2,
            "DictReader trả chuỗi cho từng ô; chương trình tự chuyển số khi cần."),
       ])

lesson(11, "Class, đối tượng và phương thức", 6,
       "Gom trạng thái và hành vi liên quan vào một đối tượng có trách nhiệm rõ ràng.",
       "Class mô tả một loại đối tượng. Khi tạo đối tượng, __init__ thường dùng "
       "để gán trạng thái ban đầu. Trong phương thức, self tham chiếu tới chính "
       "đối tượng đang nhận lời gọi. self.width thuộc một đối tượng cụ thể; "
       "hai hình chữ nhật có thể mang kích thước khác nhau. Phương thức có "
       "thể trả kết quả để phần nhập xuất quyết định cách hiển thị.\n\n"
       "Tách phần tính toán giúp kiểm tra các phương thức độc lập. Với bảng điểm, "
       "nên tính trung bình từ dữ liệu gốc, áp dụng ngưỡng trên giá trị chưa "
       "làm tròn và chỉ định dạng ở cuối. Làm tròn trước khi phân loại có thể "
       "đẩy một kết quả vượt ngưỡng không đúng. Tổ chức class là mục tiêu học "
       "thiết kế; bộ chấm hiện kiểm tra I/O nên không suy ra chất lượng OOP chỉ "
       "từ điểm test. Dùng bài đọc code hoặc rubric riêng nếu cần đánh giá thiết kế.",
       'class Box:\n    def __init__(self, size):\n        self.size = size\n\n    def doubled(self):\n        return 2 * self.size\n\nfirst = Box(3)\nsecond = Box(8)\nprint(first.doubled(), second.doubled())  # 6 16',
       "- Quên self ở tham số đầu của phương thức instance.\n- Dùng một list chung ở cấp class cho mọi đối tượng.\n"
       "- Làm tròn điểm trước khi xét ngưỡng xếp loại.",
       [22, 12], "https://docs.python.org/3/tutorial/classes.html#class-objects", [
           ("self trong phương thức instance thường tham chiếu tới gì?", ["Tệp Python", "Đối tượng hiện tại", "Toàn bộ máy chủ", "Tên class dưới dạng chuỗi"], 1,
            "self là tham số nhận đối tượng mà phương thức được gọi trên đó."),
           ("Vai trò thường gặp của __init__ là gì?", ["In mọi dữ liệu", "Khởi tạo trạng thái đối tượng", "Chấm điểm", "Xóa class"], 1,
            "__init__ gán thuộc tính và thiết lập trạng thái ban đầu cho đối tượng."),
           ("Khi xếp loại theo trung bình, nên làm tròn lúc nào?", ["Trước khi tính tổng", "Trước khi so ngưỡng", "Chỉ ở bước hiển thị", "Làm tròn mọi điểm về số nguyên"], 2,
            "So ngưỡng bằng giá trị gốc tránh thay đổi phân loại do định dạng."),
       ])

lesson(12, "Đóng gói và cập nhật trạng thái", 6,
       "Thiết kế các thao tác bảo toàn điều kiện đúng của hệ thống qua nhiều lệnh.",
       "Một đối tượng có thể lưu trạng thái thay đổi theo thời gian, như tồn kho "
       "hoặc số dư. Điều kiện bất biến là điều phải còn đúng sau mỗi thao tác: "
       "ví dụ số dư không âm. Kiểm tra tiền điều kiện trước khi cập nhật giúp "
       "lệnh thất bại giữ nguyên dữ liệu. Đừng trừ rồi mới kiểm tra vì phải "
       "khôi phục chính xác mọi thay đổi nếu thất bại.\n\n"
       "Dùng dict ánh xạ mã tới đối tượng để nhiều tài khoản độc lập. Phân biệt "
       "trạng thái không tồn tại với tồn tại nhưng giá trị bằng 0: kiểm tra "
       "mã in accounts thay vì chỉ dựa vào giá trị có đúng hay sai. Khi xử lý "
       "chuỗi lệnh, kiểm thử cả thứ tự: tạo, nạp, rút thất bại, xem số dư, "
       "rồi tạo lặp. Kế thừa có thể mở rộng hành vi, nhưng chỉ nên thêm khi "
       "có quan hệ loại con rõ ràng; bài hiện tại không cần tạo phân cấp class.",
       'class Counter:\n    def __init__(self):\n        self.value = 0\n\n    def decrease(self, amount):\n        if amount > self.value:\n            return False\n        self.value -= amount\n        return True\n\ncounter = Counter()\nprint(counter.decrease(1), counter.value)  # False 0',
       "- Trừ trước khi kiểm tra đủ số dư.\n- Tạo lại đối tượng trong mỗi lệnh nên mất trạng thái.\n"
       "- Tạo trùng mã vô tình đặt lại số dư về 0.",
       [23, 24], "https://docs.python.org/3/tutorial/classes.html#instance-objects", [
           ("Lệnh rút vượt số dư cần thay đổi trạng thái thế nào?", ["Đặt số dư bằng 0", "Trừ để số dư âm", "Giữ nguyên số dư", "Xóa tài khoản"], 2,
            "Thao tác thất bại không thay đổi dữ liệu; điều kiện số dư không âm được giữ."),
           ("Để phân biệt tài khoản chưa có với số dư bằng 0, nên kiểm tra gì?", ["bool(balance)", "Mã có trong dictionary hay không", "Số ký tự trong mã", "Mã luôn phải là số"], 1,
            "Kiểm tra thành viên xét sự tồn tại, độc lập với giá trị số dư."),
           ("Đối tượng quản lý nhiều lệnh nên được tạo ở đâu?", ["Một lần trước vòng xử lý lệnh", "Tạo lại mỗi khi đọc lệnh", "Sau khi xử lý hết", "Trong print"], 0,
            "Một đối tượng được giữ qua vòng lặp mới bảo toàn trạng thái giữa các lệnh."),
       ])

# Short, independently authored retrieval passages. No exercise answers or tests.
KNOWLEDGE = [
    (1, "input và kiểu chuỗi", "input", "input() đọc một dòng, bỏ dấu xuống dòng kết thúc và trả str. Nếu cần số nguyên, dùng int trên kết quả. Không truyền lời nhắc vào input khi hệ thống chấm yêu cầu stdout chỉ chứa kết quả.", "library/functions.html#input"),
    (1, "Ép kiểu sang số nguyên", "int ValueError", "int('42') tạo số nguyên 42; int('abc') gây ValueError. Đổi kiểu trước khi cộng nếu dữ liệu đến từ input. Phép '4' + '2' nối chuỗi thành '42', khác 4 + 2 bằng 6.", "library/functions.html#int"),
    (1, "Chia nguyên và chia thực", "int float // /", "Toán tử / tạo kết quả chia thực; // là chia lấy phần nguyên theo hướng âm vô cùng. Với hai số không âm, // hữu ích khi biết kết quả cần là số nguyên. Hãy xét kỹ quy ước làm tròn nếu dữ liệu có số âm.", "library/stdtypes.html#numeric-types-int-float-complex"),
    (1, "Phần dư và chẵn lẻ", "modulo % if", "N chia hết cho 2 khi N % 2 == 0, kể cả N âm hoặc bằng 0. Dùng == để so sánh, không dùng = trong điều kiện. Kết quả phần dư có liên quan tới dấu của số chia trong Python.", "reference/expressions.html#binary-arithmetic-operations"),
    (1, "Đầu ra không thêm nhãn", "stdout print input", "Bài chấm tự động so sánh đầu ra với định dạng đã công bố. Nếu đề yêu cầu một số, chỉ in số đó, không thêm 'Kết quả:'. print(a, b) mặc định đặt một dấu cách ở giữa và một dấu xuống dòng ở cuối.", "library/functions.html#print"),
    (1, "Chỉ số chuỗi", "str index IndexError", "Chuỗi có chỉ số bắt đầu từ 0; chỉ số -1 chỉ ký tự cuối khi chuỗi không rỗng. Truy cập ngoài phạm vi gây IndexError. Với dữ liệu có thể rỗng, kiểm tra độ dài trước khi đọc một ký tự cụ thể.", "tutorial/introduction.html#strings"),
    (1, "Cận phép cắt", "slicing start stop step", "s[start:stop:step] lấy start nhưng không lấy stop. Bỏ cận cho phép dùng giá trị mặc định phù hợp với bước. Bước không được bằng 0; bước âm cho phép đi theo chiều ngược. Phép cắt trả một chuỗi mới.", "library/stdtypes.html#common-sequence-operations"),
    (1, "Chuỗi bất biến", "str immutable lower", "Không thể thay ký tự bằng phép gán s[0] = 'A'. Hãy tạo chuỗi mới rồi gán lại tên nếu cần. lower, upper và replace trả kết quả mới, nên gọi chúng mà bỏ kết quả sẽ không làm biến ban đầu thay đổi.", "library/stdtypes.html#text-sequence-type-str"),
    (1, "Khoảng trắng và strip", "strip space input", "strip() bỏ các ký tự khoảng trắng ở hai đầu chuỗi theo mặc định. Đây không phải thao tác bắt buộc sau input. Nếu đề yêu cầu giữ nguyên dấu cách hoặc đếm ký tự, strip có thể làm mất dữ liệu và khiến kết quả sai.", "library/stdtypes.html#str.strip"),
    (1, "Kiểm tra thành viên chuỗi", "in lower vowel", "Toán tử in kiểm tra một chuỗi có là chuỗi con của chuỗi khác hay không. Khi xét từng ký tự thuộc một nhóm, có thể duyệt rồi dùng in với nhóm ký tự. Chuẩn hóa lower chỉ khi bài yêu cầu không phân biệt hoa thường.", "reference/expressions.html#membership-test-operations"),
    (2, "Thứ tự nhánh if elif", "if elif else threshold", "Trong chuỗi if/elif/else, chỉ nhánh đầu tiên có điều kiện đúng được thực hiện. Khi xét nhiều ngưỡng giảm dần, kiểm tra ngưỡng cao trước. Điều kiện bao gồm hay không bao gồm ranh giới phải đúng như đề.", "tutorial/controlflow.html#if-statements"),
    (2, "Cận dừng của range", "range for off-by-one", "range(start, stop) không chứa stop. Muốn đi qua một giá trị cuối đã biết, xác định cận dừng sau giá trị đó theo hướng bước nhảy. Dãy có thể rỗng; khi ấy thân for không chạy và biến tích lũy giữ giá trị khởi tạo.", "library/stdtypes.html#ranges"),
    (2, "Tổng và tích lũy", "accumulator sum product", "Biến cộng dồn thường bắt đầu từ 0, biến nhân dồn thường bắt đầu từ 1. Khởi tạo trước vòng lặp, cập nhật trong vòng lặp và in sau khi hoàn tất. Khởi tạo lại trong từng lượt chỉ giữ kết quả của lượt cuối.", "tutorial/controlflow.html#for-statements"),
    (2, "Điều kiện dừng của while", "while infinite loop", "while kiểm tra điều kiện trước mỗi lượt. Xác định một đại lượng thay đổi theo hướng tiến tới điểm dừng, rồi kiểm tra mọi nhánh đều cập nhật nó khi cần. Khi chương trình chạy mãi, xem lại biến điều khiển và các nhánh continue.", "reference/compound_stmts.html#the-while-statement"),
    (2, "break và continue", "break continue loop", "break thoát vòng lặp gần nhất, còn continue chuyển sang lượt tiếp theo của vòng lặp đó. Trong while, continue có thể bỏ qua câu cập nhật nằm cuối thân. Đặt câu cập nhật ở vị trí bảo đảm chương trình vẫn tiến triển.", "tutorial/controlflow.html#break-and-continue-statements"),
    (2, "Vòng lặp lồng nhau", "nested for complexity", "Một lượt vòng ngoài có thể chạy nhiều lượt vòng trong. Nếu cả hai độc lập chạy N lần, số bước xấp xỉ N². Trước khi tối ưu, kiểm tra cận, biến chỉ số và nơi khởi tạo dữ liệu của từng lượt ngoài.", "tutorial/controlflow.html#for-statements"),
    (2, "Số nguyên tố và số chính phương", "prime isqrt square", "Số nguyên tố phải lớn hơn 1. Nếu có một ước lớn hơn căn bậc hai, sẽ có ước tương ứng nhỏ hơn căn đó. Khi thử ước đến căn, phải lấy cả trường hợp bằng căn để phát hiện số chính phương.", "library/math.html#math.isqrt"),
    (2, "Ca biên trong bài toán", "edge case testing empty zero", "Ca biên gồm đầu vào nhỏ nhất, rỗng, 0, âm hoặc đúng tại ngưỡng. Chọn ca theo định nghĩa bài thay vì chỉ thay vài số ngẫu nhiên. Ghi kết quả mong đợi bằng tay trước khi chạy để có tiêu chuẩn đối chiếu độc lập.", "library/unittest.html#basic-example"),
    (2, "Thụt lề nhất quán", "IndentationError SyntaxError indent", "Python dùng thụt lề để nhận biết khối lệnh. Sau if, for, while, def hoặc class có dấu hai chấm và thân thụt vào. Tránh trộn tab với dấu cách; các dòng cùng khối cần cùng mức thụt. Đọc vị trí báo lỗi rồi xem cả dòng trước.", "reference/lexical_analysis.html#indentation"),
    (2, "Lỗi lệch một đơn vị", "off-by-one range index", "Sai một đơn vị thường xảy ra do nhầm cận được lấy với cận bị loại. Với một vòng lặp, liệt kê giá trị đầu, giá trị cuối và số lượt dự kiến. Thử dữ liệu có một phần tử để phát hiện nhanh việc bỏ mất đầu hoặc cuối.", "library/stdtypes.html#ranges"),
    (3, "return khác print", "function return print None", "return gửi giá trị về nơi gọi và kết thúc lần chạy hàm. print chỉ tạo đầu ra; giá trị trả về của print là None. Nếu ngoài hàm cần dùng kết quả để tính tiếp, hãy return thay vì chỉ in bên trong.", "tutorial/controlflow.html#defining-functions"),
    (3, "Phạm vi biến cục bộ", "scope local NameError", "Biến gán trong hàm thường là biến cục bộ. Một tên chỉ tồn tại trong một lần gọi hàm không tự xuất hiện bên ngoài. Truyền giá trị bằng tham số và return kết quả giúp tránh phụ thuộc vào biến toàn cục khó kiểm tra.", "tutorial/classes.html#python-scopes-and-namespaces"),
    (3, "Tham số và đối số", "parameter argument def", "Tham số xuất hiện trong phần định nghĩa hàm; đối số là giá trị truyền vào khi gọi. Số lượng và thứ tự cần phù hợp, trừ khi dùng đối số theo tên hay giá trị mặc định. Thông báo TypeError thường chỉ ra một đối số thiếu hoặc thừa.", "tutorial/controlflow.html#more-on-defining-functions"),
    (3, "Giá trị mặc định thay đổi được", "mutable default list function", "Giá trị mặc định của tham số được tính khi định nghĩa hàm. Dùng list rỗng làm mặc định có thể khiến nhiều lần gọi cùng dùng một list. Một cách thường dùng là mặc định None, rồi tạo list mới bên trong khi cần.", "tutorial/controlflow.html#default-argument-values"),
    (3, "Import thư viện chuẩn", "import math module", "import math đưa tên module vào phạm vi; from math import gcd đưa trực tiếp tên gcd vào phạm vi. Dùng tên nhất quán với cách import. Tránh đặt tệp riêng trùng tên module chuẩn, vì việc tìm module có thể chọn tệp không mong muốn.", "tutorial/modules.html"),
    (3, "Đệ quy và trường hợp cơ sở", "recursion base case", "Hàm đệ quy gọi lại chính nó trên bài toán nhỏ hơn. Cần trường hợp cơ sở trả kết quả trực tiếp và lời gọi tiến gần cơ sở đó. Đệ quy quá sâu có thể báo RecursionError; nhiều bài tính dãy có thể viết bằng vòng lặp.", "library/exceptions.html#RecursionError"),
    (3, "Tránh tính lại kết quả", "memoization Fibonacci complexity", "Một công thức đệ quy có thể gọi lại cùng một bài toán con nhiều lần. Lưu kết quả đã tính hoặc cập nhật theo thứ tự bằng vòng lặp làm giảm công việc lặp lại. Cần cân nhắc cả thời gian lẫn bộ nhớ khi chọn phương án.", "library/functools.html#functools.cache"),
    (3, "Tìm kiếm nhị phân", "binary search sorted lower_bound", "Tìm nhị phân dựa trên thứ tự của dữ liệu để bỏ một nửa khoảng sau mỗi lượt. Mỗi nhánh phải làm khoảng nhỏ lại. Với yêu cầu vị trí đầu tiên, tìm thấy một phần tử chưa đủ để dừng vì bên trái có thể còn giá trị bằng nó.", "library/bisect.html#bisect.bisect_left"),
    (3, "Sắp xếp tại chỗ và tạo bản mới", "sort sorted None", "list.sort() sửa list tại chỗ và trả None; sorted(data) tạo list mới đã sắp xếp. Gán values = values.sort() sẽ khiến values thành None. Chọn cách dùng theo việc có cần giữ dữ liệu gốc hay không.", "howto/sorting.html#sorting-basics"),
    (3, "Khóa sắp xếp nhiều tiêu chí", "sort key lambda tuple tie", "key nhận hàm lấy giá trị so sánh. Tuple được so sánh lần lượt từng thành phần, nên có thể dùng một cặp khóa để biểu diễn ưu tiên chính và phụ. Với số giảm dần nhưng tên tăng dần, có thể đổi dấu thành phần số.", "howto/sorting.html#key-functions"),
    (4, "List và chỉ số cuối", "list IndexError len", "List có N phần tử dùng các chỉ số không âm từ 0 đến N-1. len trả số phần tử, không trả chỉ số cuối. Nếu N bằng 0, không có phần tử đầu hoặc cuối; xử lý trường hợp rỗng trước phép truy cập.", "tutorial/datastructures.html#more-on-lists"),
    (4, "Bản sao nông và tham chiếu", "copy reference list alias", "b = a không sao chép đối tượng list; thay đổi qua một tên có thể nhìn thấy qua tên còn lại. a.copy() tạo bản sao nông. Với list lồng nhau, các phần tử con vẫn có thể được chia sẻ nên cần hiểu độ sâu sao chép.", "library/copy.html"),
    (4, "Tuple bất biến", "tuple immutable unpacking", "Tuple giữ thứ tự và không cho phép gán lại một phần tử trực tiếp. Có thể mở gói tuple thành nhiều biến khi số lượng tương ứng. Một tuple có thể chứa đối tượng thay đổi được; tính bất biến của tuple không làm các đối tượng con bất biến.", "tutorial/datastructures.html#tuples-and-sequences"),
    (4, "Set và loại trùng", "set duplicate order", "Set chứa các phần tử duy nhất và không có thứ tự chỉ số như list. Nó phù hợp để kiểm tra đã gặp một giá trị. Nếu kết quả cần giữ thứ tự đầu vào, dùng thêm list kết quả thay vì in trực tiếp set.", "tutorial/datastructures.html#sets"),
    (4, "Dictionary và khóa thiếu", "dict KeyError get", "Truy cập d[key] với khóa chưa có gây KeyError. d.get(key, default) trả giá trị mặc định và không tự thêm khóa. Để cập nhật một bộ đếm, đọc giá trị cũ với mặc định rồi gán lại giá trị tăng lên.", "library/stdtypes.html#dict.get"),
    (4, "items khi duyệt dictionary", "dict items key value", "Duyệt trực tiếp dictionary cho ra khóa. d.items() cho các cặp khóa và giá trị, thuận tiện mở gói thành hai biến. Tránh thay đổi kích thước dictionary trong lúc đang duyệt chính nó; có thể tạo danh sách khóa riêng nếu cần sửa.", "tutorial/datastructures.html#looping-techniques"),
    (4, "Tần suất theo dữ liệu chuẩn hóa", "frequency lowercase Counter", "Trước khi đếm, quyết định khóa đại diện có phân biệt hoa thường hay dấu câu không theo đề. Chuẩn hóa sai làm gộp dữ liệu cần tách, còn quên chuẩn hóa làm tách dữ liệu cần gộp. Dictionary và collections.Counter là hai lựa chọn cho bộ đếm.", "library/collections.html#collections.Counter"),
    (4, "Danh sách toàn số âm", "max negative initial", "Khi tìm giá trị lớn nhất của list không rỗng, khởi tạo từ phần tử đầu giúp tránh giả định dữ liệu có số dương. Đặt ban đầu bằng 0 sẽ trả sai nếu mọi phần tử đều âm. Nếu list có thể rỗng, cần chính sách riêng do đề quy định.", "library/functions.html#max"),
    (4, "Tách từ theo khoảng trắng", "split whitespace word", "str.split() không truyền đối số gom các đoạn khoảng trắng liên tiếp làm ranh giới và bỏ đoạn rỗng ở hai đầu. Nó khác split(' ') khi có nhiều dấu cách hoặc tab. Chọn đúng định nghĩa từ đã công bố trong bài.", "library/stdtypes.html#str.split"),
    (4, "Gom chuỗi bằng join", "join str output", "separator.join(parts) nối các chuỗi với dấu phân cách giữa chúng. Các phần tử cần là str; nếu là số, đổi bằng str trước. Với danh sách rỗng, join trả chuỗi rỗng, hữu ích khi đề yêu cầu đầu ra rỗng cho dữ liệu rỗng.", "library/stdtypes.html#str.join"),
    (5, "stdin và số dòng", "stdin multiline input EOFError", "input đọc một dòng; gọi khi đã hết dữ liệu có thể gây EOFError. Khi đề cung cấp số dòng N, đọc đúng N dòng. Dòng rỗng khác với hết luồng: input có thể trả chuỗi rỗng cho một dòng chỉ có ký tự xuống dòng.", "library/functions.html#input"),
    (5, "Độ dài văn bản", "len newline Unicode string", "len của str đếm các mã ký tự Python trong chuỗi, không phải số byte UTF-8. Nếu nối các dòng bằng dấu xuống dòng, độ dài khác tổng len từng dòng. Phải theo quy định của đề về việc có tính ký tự xuống dòng hay không.", "library/stdtypes.html#text-sequence-type-str"),
    (5, "ValueError và lỗi chuyển kiểu", "ValueError int float except", "ValueError cho biết kiểu đối số có thể đúng nhưng giá trị không phù hợp, chẳng hạn int('abc'). Bắt lỗi quanh thao tác chuyển đổi và trả thông báo đã công bố. Đừng che mọi lỗi bằng except quá rộng vì khó phân biệt lỗi dữ liệu với lỗi lập trình.", "library/exceptions.html#ValueError"),
    (5, "Chia cho không", "ZeroDivisionError division zero", "Phép chia có mẫu số 0 gây ZeroDivisionError với các kiểu số thông dụng. Có thể kiểm tra mẫu số trước hoặc bắt đúng ngoại lệ. Nếu cả dữ liệu không hợp lệ và mẫu số 0 đều có thể xảy ra, thứ tự ưu tiên lỗi cần theo đề.", "library/exceptions.html#ZeroDivisionError"),
    (5, "Định dạng số thập phân", "f-string precision format float", "f-string với định dạng .2f in đúng hai chữ số sau dấu chấm. Định dạng là bước hiển thị, không nên làm tròn dữ liệu trước các phép so ngưỡng nếu đề không yêu cầu. Số thực nhị phân có thể không biểu diễn chính xác mọi phân số thập phân.", "tutorial/floatingpoint.html"),
    (5, "Đọc JSON an toàn bằng parser", "json loads eval", "json.loads phân tích chuỗi JSON thành đối tượng Python và không đánh giá nó như mã Python. Array thành list, object thành dict, true thành True và null thành None. Dữ liệu JSON hợp lệ không đồng nghĩa mọi trường đều đúng cấu trúc ứng dụng cần.", "library/json.html#json.loads"),
    (5, "JSON và tên trường", "json dict schema KeyError", "Sau khi loads, đọc đúng khóa đã công bố như record['score']; tên trường phân biệt hoa thường. Cần biết lớp ngoài cùng là list hay dict trước khi duyệt. Nếu dữ liệu không được đảm bảo, kiểm tra cấu trúc thay vì giả định mọi khóa đều tồn tại.", "library/json.html"),
    (5, "CSV có dấu phẩy trong ô", "csv quote DictReader", "CSV có thể đặt một ô trong ngoặc kép khi ô chứa dấu phẩy; dấu ngoặc kép bên trong được thoát theo quy tắc CSV. csv.reader và DictReader hiểu các quy tắc này. split(',') thủ công có thể tách sai số cột.", "library/csv.html#csv.reader"),
    (5, "Chuyển số trong CSV", "csv int quantity price", "DictReader mặc định trả giá trị ô là chuỗi. Đổi quantity và price sang kiểu số phù hợp trước khi nhân. Một bảng chỉ có tiêu đề không có bản ghi là trường hợp hợp lệ nếu đề cho phép; biến tổng khởi tạo 0 sẽ xử lý tự nhiên.", "library/csv.html#csv.DictReader"),
    (5, "with open và encoding", "file open utf-8 context manager", "Khi làm việc với tệp thật, with open(path, encoding='utf-8') giúp tệp được đóng khi thoát khối. Chế độ w ghi đè tệp cũ, a ghi thêm. Lab VivaCode nhận dữ liệu qua stdin nên bài không yêu cầu tệp phụ nếu đề không nói rõ.", "tutorial/inputoutput.html#reading-and-writing-files"),
    (6, "Class và đối tượng", "class object instance", "Class xác định hành vi và cấu trúc của một loại đối tượng. Mỗi instance có thể giữ dữ liệu riêng. Tổ chức tốt giúp tách thao tác nghiệp vụ khỏi nhập xuất; có class chưa tự động bảo đảm thiết kế hay hoặc kết quả đúng.", "tutorial/classes.html#class-objects"),
    (6, "Khởi tạo __init__", "__init__ constructor self", "__init__ được gọi khi một instance mới đã được tạo để thiết lập trạng thái ban đầu. Gán self.attribute lưu dữ liệu trên instance. Không trả một kết quả tùy ý từ __init__; nếu cần giá trị tính toán, đặt trong một phương thức khác.", "tutorial/classes.html#class-objects"),
    (6, "self và phương thức", "self method instance", "Trong phương thức instance, tham số đầu thường đặt tên self và nhận đối tượng hiện tại. Khi gọi obj.method(x), Python truyền obj vào tham số đó. Dùng self để truy cập thuộc tính và gọi các phương thức của cùng đối tượng.", "tutorial/classes.html#method-objects"),
    (6, "Thuộc tính instance và class", "class attribute mutable shared", "Thuộc tính ở cấp class được chia sẻ qua cơ chế tra cứu class. Một list đặt ở cấp class có thể bị dùng chung ngoài ý muốn giữa nhiều instance. Dữ liệu riêng thay đổi theo từng đối tượng thường nên tạo trong __init__.", "tutorial/classes.html#class-and-instance-variables"),
    (6, "Đóng gói hành vi", "encapsulation method invariant", "Đưa cập nhật trạng thái qua phương thức giúp tập trung các kiểm tra nghiệp vụ ở một nơi. Ví dụ kiểm tra đủ số dư trước khi giảm. Dấu gạch dưới trong tên là quy ước về sử dụng nội bộ, không phải rào cản bảo mật tuyệt đối trong Python.", "tutorial/classes.html#private-variables"),
    (6, "Tiền điều kiện của thao tác", "precondition state update rollback", "Kiểm tra các điều kiện cần trước khi thay đổi trạng thái giúp lệnh thất bại giữ nguyên dữ liệu. Tránh cập nhật một phần rồi mới phát hiện lỗi. Trong mô phỏng, kiểm tra kết quả và trạng thái ở lệnh kế tiếp để phát hiện cập nhật sai.", "tutorial/classes.html#instance-objects"),
    (6, "Phân biệt không có và bằng không", "dict membership zero bool", "Giá trị 0 có bool là False, nhưng một mục có giá trị 0 vẫn tồn tại trong dict. Nếu sự tồn tại là điều quan trọng, dùng key in mapping. Đừng suy ra tài khoản chưa tạo chỉ từ việc số dư hiện tại bằng 0.", "library/stdtypes.html#mapping-types-dict"),
    (6, "Sắp xếp đối tượng", "object sorted key lambda", "Các đối tượng tự viết không nhất thiết so sánh trực tiếp được. Truyền key để lấy thuộc tính hoặc giá trị tính toán cần dùng. Nếu nhiều tiêu chí, tạo tuple khóa; giữ quy tắc phá hòa rõ ràng để đầu ra xác định.", "howto/sorting.html#key-functions"),
    (6, "Kế thừa và super", "inheritance super override", "Class con có thể mở rộng hoặc ghi đè phương thức của class cha. super hỗ trợ gọi triển khai theo thứ tự giải quyết phương thức. Chỉ dùng kế thừa khi quan hệ loại con có ý nghĩa; kết hợp các đối tượng thường đơn giản hơn cho trách nhiệm độc lập.", "tutorial/classes.html#inheritance"),
    (6, "Điểm test và đánh giá thiết kế", "judge OOP rubric testing", "Test I/O kiểm tra hành vi trên các đầu vào đã chọn; nó không tự chứng minh mọi đầu vào đều đúng hoặc chất lượng thiết kế OOP. Nếu yêu cầu cấu trúc class, cần luật kiểm tra xác định hoặc rubric đọc code riêng. LLM giải thích kết quả không quyết định điểm chính thức.", "library/unittest.html"),
]


def build_material():
    write_json("lessons.json", LESSONS)
    write_json("quizzes.json", QUIZZES)
    chapters = []
    for chapter in range(1, 7):
        chapter_id = f"ch-{chapter:02d}"
        lessons = [item for item in LESSONS if item["chapter_id"] == chapter_id]
        exercises = [item for item in EXERCISES if item["chapter_id"] == chapter_id]
        # Four learning goals, one per exercise; lesson association is explicit.
        sub_goals = []
        for i, item in enumerate(exercises):
            related_lesson = next(l for l in lessons if item["id"] in l["exercise_ids"])
            sub_goals.append({
                "id": f"sg-{(chapter - 1) * 4 + i + 1:03d}", "title": item["title"],
                "difficulty": item["difficulty"], "status": "available",
                "description": related_lesson["summary"],
                "lesson_id": related_lesson["id"], "exercise_id": item["id"],
            })
        chapters.append({"id": chapter_id, "title": f"Chương {chapter}: {CHAPTER_TITLES[chapter - 1]}",
                         "progress": 0, "order": chapter, "sub_goals": sub_goals,
                         "lesson_ids": [l["id"] for l in lessons],
                         "exercise_ids": [e["id"] for e in exercises]})
    write_json("learning_paths.json", chapters)
    knowledge = []
    for i, (chapter, title, tags, content, url) in enumerate(KNOWLEDGE, 1):
        knowledge.append({
            "id": f"kb-{i:03d}", "title": title, "content": content,
            "category": CHAPTER_TITLES[chapter - 1], "chapter_id": f"ch-{chapter:02d}",
            "tags": tags.split(), "source_url": "https://docs.python.org/3/" + url,
            "source_title": "Tài liệu Python chính thức", "source_type": "official_documentation",
            "author": "VivaCode", "language": "vi", "version": 1,
        })
    write_json("knowledge_base.json", knowledge)
    write_json("user_progress.json", {
        "name": "Người học", "department": "Lập trình Python cùng VivaCode",
        "level": 1, "xp": 0, "study_hours": 0, "documents_read": 0,
        "streak_days": 0, "completed_topics": [], "completed_lessons": [],
        "completed_exercises": [], "skills": [
            {"name": name, "progress": 0} for name in CHAPTER_TITLES
        ], "weaknesses": [],
    })
    return len(LESSONS), sum(len(q["questions"]) for q in QUIZZES), len(knowledge)


if __name__ == "__main__":
    print("Wrote lessons, quiz questions and knowledge passages:", build_material())
