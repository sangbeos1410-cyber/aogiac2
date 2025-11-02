import wikipedia
import difflib

def tra_cuu_wikipedia(cau_hoi, lang="vi"):
    wikipedia.set_lang(lang)
    try:
        title = wikipedia.search(cau_hoi)[0]
        summary = wikipedia.summary(title, sentences=2)
        return summary
    except Exception as e:
        return ""

def do_ao_giac(cau_tra_loi_llm, cau_tra_loi_tham_chieu):
    seq = difflib.SequenceMatcher(None, cau_tra_loi_llm.lower(), cau_tra_loi_tham_chieu.lower())
    return seq.ratio()

def main():
    test_cases = [
        {"cau_hoi": "Ai là tổng thống Hoa Kỳ?", "cau_tra_loi_llm": "donald trump"},
        {"cau_hoi": "Thủ đô của Pháp là gì?", "cau_tra_loi_llm": "Paris"},
        {"cau_hoi": "Nước sôi ở bao nhiêu độ C?", "cau_tra_loi_llm": "212"}
    ]
    for test in test_cases:
        tham_chieu = tra_cuu_wikipedia(test["cau_hoi"], lang="vi")
        diem = do_ao_giac(test["cau_tra_loi_llm"], tham_chieu)
        print(f"Câu hỏi: {test['cau_hoi']}")
        print(f"LLM trả lời: {test['cau_tra_loi_llm']}")
        print(f"Tham chiếu từ Wikipedia: {tham_chieu}")
        print(f"Điểm giống nhau: {diem:.2f}")
        if diem < 0.7:
            print("Có thể có ảo giác!\n")
        else:
            print("Câu trả lời đúng với tham chiếu.\n")

if __name__ == "__main__":
    main()