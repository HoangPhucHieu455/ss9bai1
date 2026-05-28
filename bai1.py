# Danh sách đơn hàng ban đầu 
delivery_orders = ["GE001","GE002","GE003-CANCEL"]

# Thêm đơn hàng vào cuối danh sách 
delivery_orders.append("GE004")

#Sửa mã đơn hàng GE002 thành GE002-UPDATE 
delivery_orders[1] = "GE002-UPDATE"

# Chèn đơn hàng hỏa tốc vào đầu danh sách 
delivery_orders.insert(0,"GE000")



#Xóa đơn hàng bị khách hủy 
delivery_orders.remove("GE003-CANCEL")


#Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế 
transferred_order = delivery_orders.pop()

print(f"Danh sách đơn hàng còn lại :{delivery_orders}")
print(f"Đơn hàng được bàn giao {transferred_order}")