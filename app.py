# Danh sách để lưu các công việc
tasks = []

def add_task(task_name):
    """Thêm một công việc mới vào danh sách."""
    tasks.append(task_name)
    print(f"Đã thêm công việc: '{task_name}'")

def complete_task(task_index):
    """Đánh dấu công việc tại vị trí task_index là đã hoàn thành."""
    if 0 <= task_index < len(tasks):
        tasks[task_index]['completed'] = True
        print(f"Đã hoàn thành: '{tasks[task_index]['name']}'")
    else:
        print(f"Không tìm thấy công việc ở vị trí {task_index}")

def delete_task(task_index):
    """Xóa công việc tại vị trí task_index khỏi danh sách."""
    if 0 <= task_index < len(tasks):
        removed = tasks.pop(task_index)
        print(f"Đã xóa công việc: '{removed['name']}'")
    else:
        print(f"Không thể xóa: không có công việc ở vị trí {task_index}")

def list_tasks():
    """In ra tất cả công việc hiện có, đánh số thứ tự."""
    print("\nDanh sách công việc:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

# --- Điểm bắt đầu của chương trình ---
if __name__ == "__main__":
    print("Chào mừng đến với ứng dụng To-Do List!")
    add_task("Học bài Git và GitHub")
    add_task("Làm bài tập thực hành ở nhà")