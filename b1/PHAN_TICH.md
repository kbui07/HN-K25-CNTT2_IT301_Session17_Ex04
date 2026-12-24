
# PHÂN TÍCH LỖI: HAI NÚT SẮP XẾP CHUYẾN FUTA BUS LINES

## 1. by_price hiện tại: khóa và kết quả

Hàm cũ:

```python
def by_price(trips):
    trips.sort(key=lambda t: t[2])
    return trips
```

Khóa của hàm hiện tại chỉ là giá vé `t[2]`.

| Chuyến | Giá | Khóa | Vị trí sau khi sắp xếp |
|---|---:|---:|---:|
| FT105 | 290 | 290 | 4 |
| FT103 | 250 | 250 | 1 |
| FT102 | 310 | 310 | 6 |
| FT108 | 290 | 290 | 5 |
| FT101 | 250 | 250 | 2 |
| FT110 | 275 | 275 | 3 |

Kết quả:

FT103 → FT101 → FT110 → FT105 → FT108 → FT102

FT103 đứng trước FT101 vì hai chuyến cùng giá 250 nghìn đồng. Python sử dụng thuật toán sắp xếp ổn định, nghĩa là các phần tử có khóa bằng nhau giữ nguyên thứ tự tương đối trong danh sách đầu vào.

Trong danh sách mở bán ban đầu, FT103 đứng trước FT101 nên sau khi sắp xếp theo giá, FT103 vẫn đứng trước FT101.

Tuy nhiên, thứ tự mở bán không phải thứ tự giờ khởi hành. Vì vậy, cần bổ sung giờ khởi hành vào khóa sắp xếp.

## 2. Lỗi làm mất thứ tự mở bán

Dòng gây lỗi là:

```python
trips.sort(key=lambda t: t[2])
```

Phương thức `sort()` sắp xếp trực tiếp list ban đầu, làm thay đổi thứ tự mở bán.

Mặc dù `by_price()` trả về list đã sắp xếp, list được trả về chính là list `trips` ban đầu. Vì vậy, khi chương trình gọi:

```python
by_price(trips)
```

danh sách gốc đã bị thay đổi.

Đến dòng:

```python
print("Thứ tự mở bán:", codes(trips))
```

chương trình in danh sách đã bị sắp xếp theo giá thay vì thứ tự mở bán ban đầu.

Cách sửa là sử dụng `sorted()`, vì hàm này tạo một list mới và không thay đổi list đầu vào.

## 3. Nếu viết return trips.sort(...)

Nếu sửa thành:

```python
def by_price(trips):
    return trips.sort(key=lambda t: (t[2], t[1]))
```

Hàm sẽ trả về `None`.

Lý do: phương thức `list.sort()` chỉ sắp xếp list tại chỗ và không trả về danh sách đã sắp xếp.

Khi chạy:

```python
codes(by_price(trips))
```

thì thực chất là:

```python
codes(None)
```

Hàm `codes()` cố duyệt qua `None`, dẫn đến lỗi:

```text
TypeError: 'NoneType' object is not iterable
```

Vì vậy, không được dùng `return trips.sort(...)` để trả về danh sách.

## 4. by_rating hiện tại: khóa và kết quả

Hàm cũ:

```python
def by_rating(trips):
    return sorted(trips, key=lambda t: (t[3], t[2]), reverse=True)
```

Khóa hiện tại là `(điểm đánh giá, giá)` và có `reverse=True`.

| Chuyến | Điểm | Giá | Khóa (điểm, giá) |
|---|---:|---:|---|
| FT105 | 4.6 | 290 | (4.6, 290) |
| FT103 | 4.6 | 250 | (4.6, 250) |
| FT102 | 4.8 | 310 | (4.8, 310) |
| FT108 | 4.9 | 290 | (4.9, 290) |
| FT101 | 4.8 | 250 | (4.8, 250) |
| FT110 | 4.6 | 275 | (4.6, 275) |

Do `reverse=True`, Python sắp xếp giảm dần cả hai thành phần trong tuple.

Kết quả:

FT108 → FT102 → FT101 → FT105 → FT110 → FT103

Các nhóm bị sai:

- Nhóm 4.8: FT102 (310 nghìn) đứng trước FT101 (250 nghìn), trong khi yêu cầu giá thấp đứng trước.
- Nhóm 4.6: FT105 (290 nghìn), FT110 (275 nghìn), FT103 (250 nghìn) bị xếp theo giá giảm dần, ngược yêu cầu.

Nguyên nhân là `reverse=True` đảo chiều toàn bộ khóa tuple, không chỉ đảo chiều điểm đánh giá.

## 5. Khóa đúng cho hai hàm

### by_price

Yêu cầu:
- Giá tăng dần.
- Cùng giá thì giờ khởi hành tăng dần.

Khóa đúng:

```python
(t[2], t[1])
```

Trong đó:
- `t[2]`: giá vé tăng dần.
- `t[1]`: giờ khởi hành tăng dần.

Vì giờ có định dạng HH:MM nên so sánh chuỗi vẫn đúng thứ tự thời gian.

### by_rating

Yêu cầu:
- Điểm đánh giá giảm dần.
- Cùng điểm thì giá tăng dần.

Khóa đúng:

```python
(-t[3], t[2])
```

Trong đó:
- `-t[3]`: đổi dấu điểm để điểm cao có giá trị nhỏ hơn, giúp sắp xếp tăng dần theo khóa.
- `t[2]`: giá tăng dần.

Không cần `reverse=True` vì dấu âm đã xử lý riêng chiều giảm dần của điểm. Thành phần giá vẫn giữ chiều tăng dần.

## 6. by_rating bằng hai lượt sorted

Có thể dùng hai lượt `sorted()` nhờ tính ổn định của thuật toán sắp xếp Python.

```python
def by_rating(trips):
    result = sorted(trips, key=lambda t: t[2])
    result = sorted(result, key=lambda t: t[3], reverse=True)
    return result
```

Giải thích:

- Lượt 1: sắp xếp giá tăng dần để xử lý tiêu chí phụ.
- Lượt 2: sắp xếp điểm giảm dần để xử lý tiêu chí chính.
- Vì `sorted()` ổn định, các chuyến có cùng điểm vẫn giữ thứ tự giá tăng dần từ lượt đầu.

Cách này cho kết quả giống khóa tuple `(-t[3], t[2])`.

## 7. Độ phức tạp

Với n chuyến:

| Tiêu chí | Độ phức tạp |
|---|---|
| Thời gian trung bình | O(n log n) |
| Thời gian xấu nhất | O(n log n) |
| Bộ nhớ phụ | O(n) |

Python sử dụng Timsort cho `sorted()`.

`sorted()` tạo danh sách mới nên cần bộ nhớ phụ để lưu kết quả. Với dữ liệu đã gần được sắp xếp, Timsort có thể hoạt động nhanh hơn; trường hợp tốt nhất có thể đạt O(n).

Nếu dùng hai lượt `sorted()`, tổng thời gian vẫn thuộc O(n log n), vì thực hiện hai lần sắp xếp. Bộ nhớ phụ vẫn ở mức O(n).

## 8. Bộ dữ liệu thử

### Bộ 1: List rỗng

Dữ liệu:

```python
trips = []
```

Kết quả mong đợi:
- by_price: []
- by_rating: []

Kết quả thực tế:
- by_price: []
- by_rating: []

### Bộ 2: Một chuyến

Dữ liệu:

```python
trips = [
    ("FT001", "08:00", 200, 4.5)
]
```

Kết quả mong đợi:
- by_price: FT001
- by_rating: FT001

Kết quả thực tế:
- by_price: FT001
- by_rating: FT001

### Bộ 3: Ba chuyến cùng giá, khác giờ

Dữ liệu:

```python
trips = [
    ("FT009", "09:15", 200, 4.6),
    ("FT002", "05:30", 200, 4.8),
    ("FT005", "13:00", 200, 4.7)
]
```

Kết quả mong đợi:
- by_price: FT002 → FT009 → FT005

Kết quả thực tế:
- by_price: FT002 → FT009 → FT005

### Bộ 4: Ba chuyến cùng điểm, khác giá

Dữ liệu:

```python
trips = [
    ("FT009", "09:15", 290, 4.7),
    ("FT002", "05:30", 250, 4.7),
    ("FT005", "13:00", 275, 4.7)
]
```

Kết quả mong đợi:
- by_rating: FT002 → FT005 → FT009

Kết quả thực tế:
- by_rating: FT002 → FT005 → FT009

### Kết luận

Sau khi sửa, hai hàm sử dụng `sorted()` với khóa tuple phù hợp. Kết quả đáp ứng đúng tiêu chí sắp xếp và không làm thay đổi danh sách chuyến theo thứ tự mở bán.
```

## 3. Kết quả chạy kiểm tra
  ```text
  ....                                                                     [100%]
  4 passed in 0.07s
  ```



## 4. Cấu trúc thư mục nộp bài

```text
[Tên Lớp]_IT301_Session17_Ex04/
│
├── sap_xep_chuyen.py
├── test_sap_xep_chuyen.py
└── PHAN_TICH.md
```

Không sửa `test_sap_xep_chuyen.py`, không đổi đoạn chạy thử trong `sap_xep_chuyen.py`.