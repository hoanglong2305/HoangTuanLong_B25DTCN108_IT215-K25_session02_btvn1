""" 
1. Trace luồng xử lí khi gọi GET /students: gửi request tới endpoint --> FastAPI nhận request --> xử lí logic bên trong hàm --> FastAPI xử lí và hiển thị lên frontend về một chuỗi và tự đóng gói nó dưới dạng chuỗi JSON
2. Lí do FastAPI không nên trả về chuỗi trong API JSON: mất cấu trúc dữ liệu, gây phức tạp cho frontend có thể phát sinh lỗi
3. Lỗi thiết kế REST endpoint: Viết sai quy tác nên dùng kebab_case thay vì camel case
"""

from fastapi import FastAPI
from typing import List

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students", response_model=List[str])
def get_students():
    return students