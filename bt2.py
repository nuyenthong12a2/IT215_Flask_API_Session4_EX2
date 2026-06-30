from fastapi import FastAPI , HTTPException ,status 

app = FastAPI(title = "Bài tập về Nhà Số 2 - Lọc Đơn  Hàng")

orders = [ 
{"id":1,"customer_name":"Nguyễn Văn An","total":250000,"status":"pending"},
{"id":2,"customer_name":"Trần Thị Bình","total":50000,"status":"paid"},
{"id":3,"customer_name":"Lê Văn Cường","total":150000,"status":"cancelled"},
{"id":4,"customer_name":"Phạm Thị Dung","total":320000,"status":"pending"}          
]
VALID_STATUS = ["peding","paid","cancelled"]

@app.get("/orders/status/{status}")
def get_order_by_order(status:str):
    if status not in VALID_STATUS:
        raise HTTPException(
            status_code = 400,
            detail = "Trạng thái đơn hàng không hợp lệ"
        )
    filtered_orders = [order for order in orders if order["status"] == status]
    return filtered_orders