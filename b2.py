class Hero:
    def use_ultimate(self):
        raise NotImplementedError("Lớp con bắt buộc phải có chiêu cuối use_ultimate!")
class Mage(Hero):
    def use_ultimate(self):
        print("Pháp Sư tung chiêu: MƯA SAO BĂNG!")

class Assassin(Hero):
    def use_ultimate(self):
        print("🗡️ Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")

print("--- LOADING TRẬN ĐẤU ---")
team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()
'''
1.Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính chất Đa hình trong Python bằng cách cho phép các đối tượng khác nhau (như Mage và Assassin) được 
xử lý qua cùng một giao diện (phương thức use_ultimate()). Điều này cho phép chương trình gọi phương thức mà không cần biết chính xác loại đối tượng đang được xử lý.
2.Đối tượng Assassin được tạo ra thành công và đưa vào mảng trận đấu. Lỗi NotImplementedError chỉ xuất hiện khi phương thức use_ultimate() được gọi trên đối tượng 
Assassin trong vòng lặp. Việc báo lỗi muộn như vậy là thảm họa vì người chơi có thể đã mong đợi một trải nghiệm mượt mà, và lỗi xảy ra trong lúc giao tranh có thể 
làm gián đoạn trò chơi và gây thất vọng.
3.Khi sử dụng module abc với decorator @abstractmethod, nếu lớp Assassin không ghi đè hàm use_ultimate(), lỗi sẽ văng ra ngay tại thời điểm khởi tạo đối tượng Assassin, 
tức là trong quá trình loading ván đấu, trước khi vào giao tranh.
4.Nguyên lý Fail Fast được thể hiện khi áp dụng Abstract Base Classes vì lỗi được phát hiện ngay lập tức khi cố gắng khởi tạo một lớp con không hoàn thành 
(không ghi đè phương thức bắt buộc). Điều này giúp phát hiện các vấn đề sớm hơn, tránh việc gây ra lỗi trong quá trình thực thi và cải thiện trải nghiệm người chơi.
'''