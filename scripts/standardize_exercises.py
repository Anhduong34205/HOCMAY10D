import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

EXERCISES_FILE = Path("backend/data/exercises.json")
with open(EXERCISES_FILE, "r", encoding="utf-8") as f:
    exercises = json.load(f)

# Từ điển chuẩn hóa dữ liệu cấu trúc cho 24 bài tập
DETAILS = {
    "ex-py-001": {
        "input_format": "Một dòng duy nhất chứa số nguyên dương N.",
        "output_format": "In dãy số từ 1 đến N trên cùng một dòng, mỗi số cách nhau bởi một dấu cách.",
        "constraints": ["1 <= N <= 10^4", "Thời gian chạy tối đa: 3.0s", "Bộ nhớ tối đa: 128MB"],
        "examples": [
            {
                "input": "5",
                "output": "1 2 3 4 5",
                "explanation": "Với N = 5, dãy số tăng dần từ 1 đến 5 gồm các số 1, 2, 3, 4, 5, in trên cùng một dòng cách nhau bởi dấu cách."
            },
            {
                "input": "1",
                "output": "1",
                "explanation": "Với N = 1, dãy số chỉ có đúng một phần tử là 1."
            }
        ]
    },
    "ex-py-002": {
        "input_format": "Một dòng duy nhất chứa số nguyên không âm N.",
        "output_format": "Một số nguyên duy nhất là giá trị N! (N giai thừa).",
        "constraints": ["0 <= N <= 20", "Thời gian chạy tối đa: 3.0s", "Bộ nhớ tối đa: 128MB"],
        "examples": [
            {
                "input": "5",
                "output": "120",
                "explanation": "5! = 1 × 2 × 3 × 4 × 5 = 120."
            },
            {
                "input": "0",
                "output": "1",
                "explanation": "Theo quy ước toán học, 0 giai thừa (0!) có giá trị bằng 1."
            }
        ]
    },
    "ex-py-003": {
        "input_format": "Một dòng duy nhất chứa một số nguyên N (có thể âm, 0 hoặc dương).",
        "output_format": "In chữ hoa 'YES' nếu N là số nguyên tố, ngược lại in 'NO'.",
        "constraints": ["-10^9 <= N <= 10^7", "Thời gian chạy tối đa: 3.0s", "Bộ nhớ tối đa: 128MB"],
        "examples": [
            {
                "input": "7",
                "output": "YES",
                "explanation": "Số 7 lớn hơn 1 và chỉ có đúng hai ước số dương là 1 và 7, do đó là số nguyên tố."
            },
            {
                "input": "4",
                "output": "NO",
                "explanation": "Số 4 có ba ước số dương là 1, 2, 4 (chia hết cho 2) nên không phải số nguyên tố."
            }
        ]
    },
    "ex-py-004": {
        "input_format": "Một dòng duy nhất chứa chuỗi ký tự S (có thể rỗng hoặc chứa khoảng trắng).",
        "output_format": "In chuỗi ký tự sau khi đã đảo ngược thứ tự các ký tự.",
        "constraints": ["Độ dài chuỗi S không vượt quá 10^4 ký tự", "Thời gian chạy tối đa: 3.0s"],
        "examples": [
            {
                "input": "Python",
                "output": "nohtyP",
                "explanation": "Ký tự cuối 'n' đảo lên đầu, tiếp theo là 'o', 'h', 't', 'y', 'P'."
            },
            {
                "input": "a b",
                "output": "b a",
                "explanation": "Khoảng trắng giữa 'a' và 'b' được giữ nguyên vị trí tương đối khi đảo ngược."
            }
        ]
    },
    "ex-py-005": {
        "input_format": "Dòng 1: Số nguyên dương N (số phần tử của danh sách).\nDòng 2: N số nguyên cách nhau bởi dấu cách.",
        "output_format": "Một số nguyên duy nhất là giá trị lớn nhất trong danh sách.",
        "constraints": ["1 <= N <= 10^5", "-10^9 <= phần tử <= 10^9"],
        "examples": [
            {
                "input": "5\n3 7 2 8 1",
                "output": "8",
                "explanation": "Trong 5 số [3, 7, 2, 8, 1], giá trị lớn nhất là 8."
            },
            {
                "input": "3\n-5 -2 -8",
                "output": "-2",
                "explanation": "Trong 3 số âm [-5, -2, -8], số lớn nhất (gần 0 nhất) là -2."
            }
        ]
    },
    "ex-py-006": {
        "input_format": "Dòng 1: Số nguyên không âm N.\nDòng 2: N số nguyên cách nhau bởi dấu cách (nếu N = 0 dòng này rỗng).",
        "output_format": "In N số đã sắp xếp theo thứ tự không giảm, cách nhau bởi một dấu cách.",
        "constraints": ["0 <= N <= 2000", "-10^6 <= phần tử <= 10^6"],
        "examples": [
            {
                "input": "4\n3 1 3 -2",
                "output": "-2 1 3 3",
                "explanation": "Sắp xếp tăng dần: -2 là nhỏ nhất, kế đến 1, và hai số 3 giữ nguyên tần suất xuất hiện."
            },
            {
                "input": "0\n",
                "output": "",
                "explanation": "Với danh sách rỗng (N = 0), không in phần tử nào."
            }
        ]
    },
    "ex-py-007": {
        "input_format": "Một dòng duy nhất chứa chuỗi ký tự chỉ gồm các chữ cái tiếng Anh viết thường (a-z).",
        "output_format": "Mỗi dòng in một cặp 'ký_tự số_lần', sắp xếp theo thứ tự bảng chữ cái a-z.",
        "constraints": ["Độ dài chuỗi từ 0 đến 10^5 ký tự", "Chỉ gồm ký tự 'a' đến 'z'"],
        "examples": [
            {
                "input": "hello",
                "output": "e 1\nh 1\nl 2\no 1",
                "explanation": "Ký tự 'e' xuất hiện 1 lần, 'h' 1 lần, 'l' 2 lần, 'o' 1 lần. Thứ tự in sắp xếp theo a-z: e < h < l < o."
            },
            {
                "input": "aab",
                "output": "a 2\nb 1",
                "explanation": "Ký tự 'a' xuất hiện 2 lần, 'b' xuất hiện 1 lần."
            }
        ]
    },
    "ex-py-008": {
        "input_format": "Một dòng duy nhất chứa số nguyên không âm N.",
        "output_format": "Một số nguyên duy nhất là giá trị của số Fibonacci thứ N (F(N)).",
        "constraints": ["0 <= N <= 50", "Quy ước: F(0) = 0, F(1) = 1, F(N) = F(N-1) + F(N-2)"],
        "examples": [
            {
                "input": "6",
                "output": "8",
                "explanation": "Dãy Fibonacci bắt đầu: F(0)=0, F(1)=1, F(2)=1, F(3)=2, F(4)=3, F(5)=5, F(6)=8."
            },
            {
                "input": "0",
                "output": "0",
                "explanation": "F(0) có giá trị bằng 0."
            }
        ]
    },
    "ex-py-009": {
        "input_format": "Toàn bộ văn bản nhiều dòng đọc từ stdin cho đến khi kết thúc (EOF).",
        "output_format": "In ba số nguyên trên cùng một dòng: 'số_dòng số_từ số_ký_tự' cách nhau bởi dấu cách.",
        "constraints": ["Tổng độ dài văn bản không vượt quá 1MB", "Từ là các chuỗi ký tự không chứa khoảng trắng."],
        "examples": [
            {
                "input": "Xin chao\nPython",
                "output": "2 3 15",
                "explanation": "Văn bản có 2 dòng ('Xin chao' và 'Python'), gồm 3 từ ('Xin', 'chao', 'Python'), tổng cộng 15 ký tự (tính cả dấu cách và ký tự xuống dòng)."
            }
        ]
    },
    "ex-py-010": {
        "input_format": "Dòng 1: Chuỗi ký tự biểu diễn số a.\nDòng 2: Chuỗi ký tự biểu diễn số b.",
        "output_format": "Nếu b là 0 in 'ZERO_DIVISION'. Nếu a hoặc b không phải số nguyên in 'INVALID'. Nếu hợp lệ in phần nguyên a // b.",
        "constraints": ["Dữ liệu vào có thể chứa chữ cái, số âm, hoặc số 0"],
        "examples": [
            {
                "input": "10\n2",
                "output": "5",
                "explanation": "Cả hai đều là số nguyên hợp lệ và b khác 0, phép chia 10 // 2 cho kết quả 5."
            },
            {
                "input": "10\n0",
                "output": "ZERO_DIVISION",
                "explanation": "Số chia b = 0, vi phạm quy tắc chia cho 0 nên xuất thông báo ZERO_DIVISION."
            },
            {
                "input": "abc\n3",
                "output": "INVALID",
                "explanation": "Chuỗi 'abc' không thể chuyển đổi thành số nguyên nên xuất thông báo INVALID."
            }
        ]
    },
    "ex-py-011": {
        "input_format": "Dòng 1: Hai số nguyên N và target cách nhau bởi dấu cách.\nDòng 2: N số nguyên đã được sắp xếp tăng dần.",
        "output_format": "Chỉ số (0-based) xuất hiện đầu tiên của target trong mảng. Nếu không tìm thấy, in -1.",
        "constraints": ["1 <= N <= 10^5", "Mảng đã được sắp xếp tăng dần", "Độ phức tạp yêu cầu: O(log N)"],
        "examples": [
            {
                "input": "5 3\n1 2 3 3 5",
                "output": "2",
                "explanation": "Số 3 xuất hiện tại chỉ số 2 và 3. Vị trí đầu tiên xuất hiện là chỉ số 2."
            },
            {
                "input": "4 6\n1 2 4 5",
                "output": "-1",
                "explanation": "Số 6 không có trong mảng, in ra -1."
            }
        ]
    },
    "ex-py-012": {
        "input_format": "Dòng 1: Số nguyên dương N (số sinh viên).\nN dòng tiếp theo: Mỗi dòng có dạng 'tên_sinh_viên điểm_số'.",
        "output_format": "In N dòng danh sách sinh viên đã sắp xếp: điểm giảm dần; nếu điểm bằng nhau thì xếp tên theo thứ tự từ điển A-Z.",
        "constraints": ["1 <= N <= 1000", "Điểm là số thực từ 0.0 đến 10.0"],
        "examples": [
            {
                "input": "3\nAn 8.5\nBinh 9.0\nCuong 8.5",
                "output": "Binh 9.0\nAn 8.5\nCuong 8.5",
                "explanation": "Bình điểm cao nhất (9.0) đứng đầu. An và Cường cùng 8.5 điểm nên so sánh tên: 'An' đứng trước 'Cuong' theo thứ tự A-Z."
            }
        ]
    },
    "ex-py-013": {
        "input_format": "Một dòng duy nhất chứa hai số nguyên a và b cách nhau bởi dấu cách.",
        "output_format": "Một số nguyên duy nhất là tổng của a và b (a + b).",
        "constraints": ["-10^9 <= a, b <= 10^9"],
        "examples": [
            {
                "input": "3 5",
                "output": "8",
                "explanation": "Tổng của 3 và 5 là 3 + 5 = 8."
            },
            {
                "input": "-4 10",
                "output": "6",
                "explanation": "Tổng của -4 và 10 là -4 + 10 = 6."
            }
        ]
    },
    "ex-py-014": {
        "input_format": "Một dòng duy nhất chứa số nguyên N.",
        "output_format": "In 'EVEN' nếu N là số chẵn, in 'ODD' nếu N là số lẻ.",
        "constraints": ["-10^9 <= N <= 10^9"],
        "examples": [
            {
                "input": "4",
                "output": "EVEN",
                "explanation": "4 chia hết cho 2 (4 % 2 == 0) nên là số chẵn (EVEN)."
            },
            {
                "input": "-3",
                "output": "ODD",
                "explanation": "-3 không chia hết cho 2 nên là số lẻ (ODD)."
            }
        ]
    },
    "ex-py-015": {
        "input_format": "Một dòng duy nhất chứa số nguyên dương N.",
        "output_format": "Một số nguyên duy nhất là tổng S = 1 + 2 + ... + N.",
        "constraints": ["1 <= N <= 10^6"],
        "examples": [
            {
                "input": "5",
                "output": "15",
                "explanation": "Tổng S = 1 + 2 + 3 + 4 + 5 = 15."
            },
            {
                "input": "10",
                "output": "55",
                "explanation": "Tổng từ 1 đến 10 là 55 (hoặc tính theo công thức 10 * 11 // 2 = 55)."
            }
        ]
    },
    "ex-py-016": {
        "input_format": "Một dòng duy nhất chứa chuỗi văn bản.",
        "output_format": "Một số nguyên duy nhất là số lượng nguyên âm tiếng Anh (không phân biệt hoa thường: a, e, i, o, u).",
        "constraints": ["Độ dài chuỗi <= 10^4"],
        "examples": [
            {
                "input": "Hello World",
                "output": "3",
                "explanation": "Chuỗi có 3 nguyên âm: 'e', 'o', 'o'."
            },
            {
                "input": "Python",
                "output": "1",
                "explanation": "Chỉ có 1 nguyên âm là chữ 'o'."
            }
        ]
    },
    "ex-py-017": {
        "input_format": "Một dòng chứa hai số nguyên dương a và b cách nhau bởi dấu cách.",
        "output_format": "Một số nguyên duy nhất là ước số chung lớn nhất gcd(a, b).",
        "constraints": ["1 <= a, b <= 10^9"],
        "examples": [
            {
                "input": "12 18",
                "output": "6",
                "explanation": "Các ước chung của 12 và 18 là 1, 2, 3, 6; trong đó ước lớn nhất là 6."
            },
            {
                "input": "7 13",
                "output": "1",
                "explanation": "7 và 13 là hai số nguyên tố cùng nhau nên ước chung lớn nhất là 1."
            }
        ]
    },
    "ex-py-018": {
        "input_format": "Dòng 1: Số nguyên dương N.\nDòng 2: N số nguyên cách nhau bởi dấu cách.",
        "output_format": "In danh sách sau khi đã loại bỏ các phần tử trùng lặp, giữ nguyên thứ tự xuất hiện đầu tiên của từng số.",
        "constraints": ["1 <= N <= 10^5"],
        "examples": [
            {
                "input": "6\n1 2 2 3 1 4",
                "output": "1 2 3 4",
                "explanation": "Số 2 và số 1 xuất hiện lặp lại ở phía sau bị loại bỏ, chỉ giữ lại vị trí đầu tiên của chúng."
            }
        ]
    },
    "ex-py-019": {
        "input_format": "Một dòng văn bản chứa các từ cách nhau bởi khoảng trắng.",
        "output_format": "In 'từ_xuất_hiện_nhiều_nhất số_lần' (chuyển về chữ thường). Nếu có nhiều từ bằng tần suất, chọn từ xuất hiện sớm nhất.",
        "constraints": ["Độ dài văn bản <= 10^5 ký tự"],
        "examples": [
            {
                "input": "apple banana apple orange",
                "output": "apple 2",
                "explanation": "Từ 'apple' xuất hiện 2 lần, nhiều nhất so với 'banana' (1 lần) và 'orange' (1 lần)."
            }
        ]
    },
    "ex-py-020": {
        "input_format": "Một dòng duy nhất chứa chuỗi định dạng JSON là danh sách các đối tượng, mỗi đối tượng có thuộc tính 'name' và 'score'.",
        "output_format": "In hai số nguyên 'số_bản_ghi tổng_điểm' cách nhau bởi dấu cách.",
        "constraints": ["Chuỗi JSON hợp lệ", "Khuyến khích dùng thư viện json của Python"],
        "examples": [
            {
                "input": '[{"name":"An","score":8},{"name":"Binh","score":7}]',
                "output": "2 15",
                "explanation": "Danh sách có 2 bản ghi, tổng điểm là 8 + 7 = 15."
            },
            {
                "input": "[]",
                "output": "0 0",
                "explanation": "Danh sách rỗng có 0 bản ghi và tổng điểm là 0."
            }
        ]
    },
    "ex-py-021": {
        "input_format": "Bảng dữ liệu CSV đọc từ stdin, dòng đầu là tiêu đề 'name,quantity,price', các dòng sau chứa dữ liệu hàng hóa.",
        "output_format": "Một số nguyên duy nhất là tổng giá trị tiền hàng (tổng quantity × price).",
        "constraints": ["Định dạng CSV chuẩn, tên hàng có thể có dấu phẩy đặt trong ngoặc kép"],
        "examples": [
            {
                "input": "name,quantity,price\nPen,2,3000",
                "output": "6000",
                "explanation": "Chỉ có 1 mặt hàng 'Pen' với số lượng 2, đơn giá 3000 -> Tổng tiền = 2 × 3000 = 6000."
            },
            {
                "input": 'name,quantity,price\n"Book, blue",3,100\nPen,2,50',
                "output": "400",
                "explanation": "Mặt hàng 1: 3 × 100 = 300; mặt hàng 2: 2 × 50 = 100 -> Tổng tiền = 300 + 100 = 400."
            }
        ]
    },
    "ex-py-022": {
        "input_format": "Dòng 1: Số nguyên dương N (số hình chữ nhật).\nN dòng tiếp theo: Mỗi dòng chứa 2 số nguyên dương là chiều rộng và chiều cao.",
        "output_format": "N dòng, mỗi dòng in hai số 'chu_vi diện_tích' tương ứng của từng hình chữ nhật.",
        "constraints": ["1 <= N <= 1000", "Chiều rộng, chiều cao <= 10^4"],
        "examples": [
            {
                "input": "2\n3 4\n1 1",
                "output": "14 12\n4 1",
                "explanation": "Hình 1 (3, 4): Chu vi = (3 + 4) × 2 = 14; Diện tích = 3 × 4 = 12.\nHình 2 (1, 1): Chu vi = (1 + 1) × 2 = 4; Diện tích = 1 × 1 = 1."
            }
        ]
    },
    "ex-py-023": {
        "input_format": "Dòng 1: Số nguyên dương Q (số lượng lệnh).\nQ dòng tiếp theo: Mỗi dòng là một lệnh thuộc 3 dạng: 'NHAP mã k', 'XUAT mã k', 'TON mã'.",
        "output_format": "Mỗi lệnh XUAT in ra 'OK' (nếu đủ hàng) hoặc 'NOT_ENOUGH' (nếu thiếu). Mỗi lệnh TON in ra số lượng tồn hiện tại.",
        "constraints": ["1 <= Q <= 10^4", "Mã hàng phân biệt hoa thường", "k là số nguyên không âm"],
        "examples": [
            {
                "input": "3\nNHAP A 5\nXUAT A 2\nTON A",
                "output": "OK\n3",
                "explanation": "Lệnh 1: Nhập 5 sản phẩm A vào kho (tồn A = 5). Không in gì.\nLệnh 2: Xuất 2 sản phẩm A. Vì tồn 5 >= 2 nên xuất thành công, in 'OK' và tồn A còn lại là 3.\nLệnh 3: Xem tồn kho sản phẩm A, in ra '3'."
            }
        ]
    },
    "ex-py-024": {
        "input_format": "Dòng 1: Số nguyên dương Q.\nQ dòng tiếp theo: Mỗi dòng là một lệnh thuộc 4 dạng: 'OPEN mã', 'DEPOSIT mã k', 'WITHDRAW mã k', 'BALANCE mã'.",
        "output_format": "In kết quả của từng lệnh trên mỗi dòng theo đúng quy định: 'OK', 'EXISTS', 'UNKNOWN', 'INSUFFICIENT' hoặc số dư tài khoản.",
        "constraints": ["1 <= Q <= 10^4", "k là số nguyên không âm"],
        "examples": [
            {
                "input": "3\nOPEN A\nDEPOSIT A 50\nBALANCE A",
                "output": "OK\nOK\n50",
                "explanation": "Lệnh 1: Mở tài khoản A thành công -> in 'OK' (số dư = 0).\nLệnh 2: Nạp 50 vào tài khoản A -> in 'OK' (số dư = 50).\nLệnh 3: Kiểm tra số dư tài khoản A -> in '50'."
            }
        ]
    }
}

count = 0
for ex in exercises:
    ex_id = ex["id"]
    if ex_id in DETAILS:
        d = DETAILS[ex_id]
        ex["input_format"] = d["input_format"]
        ex["output_format"] = d["output_format"]
        ex["constraints"] = d["constraints"]
        ex["examples"] = d["examples"]
        count += 1

with open(EXERCISES_FILE, "w", encoding="utf-8") as f:
    json.dump(exercises, f, ensure_ascii=False, indent=2)

print(f"Đã chuẩn hóa thành công đầy đủ input_format, output_format, constraints và examples có giải thích cho {count}/24 bài tập!")

