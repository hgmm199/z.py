import discord
from discord.ext import commands
import asyncio
import os
import sys

# --- CẤU HÌNH CỐ ĐỊNH (Nếu lười nhập thì điền vào đây) ---
MY_TOKEN = "token" 
LINK_STREAM = "https://www.twitch.tv/discord" # Link chuẩn để hiện nút tím

# --- HÀM HỖ TRỢ GIAO DIỆN MENU ---
def clear_screen():
    # Xóa màn hình cho sạch (Windows dùng cls, Linux/Mac dùng clear)
    os.system('cls' if os.name == 'nt' else 'clear')

def show_banner():
    clear_screen()
    print("╔══════════════════════════════════════════════════╗")
    print("║           TOOL SET STATUS DISCORD V2             ║")
    print("║           (Hỗ trợ Nút Tím Livestream)            ║")
    print("╚══════════════════════════════════════════════════╝")
    print(f"[*] Token hiện tại: {MY_TOKEN[:10]}...******")
    print("----------------------------------------------------")

# --- KHỞI TẠO BOT ---
bot = commands.Bot(command_prefix="!", self_bot=True)

# Biến lưu status hiện tại
current_status_text = "Đang Livestream"

@bot.event
async def on_ready():
    # Khi bot chạy xong, in thông báo đẹp
    print(f"\n[✅] Đăng nhập thành công: {bot.user.name} (ID: {bot.user.id})")
    print(f"[🟣] Đang set trạng thái: {current_status_text}")
    print("\n>>> HƯỚNG DẪN SỬ DỤNG KHI ĐANG CHẠY:")
    print("    Gõ lệnh này vào bất kỳ khung chat nào của Discord:")
    print("    !set <nội dung mới>  (Ví dụ: !set Đang ngủ)")
    
    # Set status lần đầu
    await bot.change_presence(activity=discord.Streaming(name=current_status_text, url=LINK_STREAM))

# --- LỆNH THAY ĐỔI TRẠNG THÁI NGAY LẬP TỨC ---
@bot.command()
async def set(ctx, *, text_moi: str):
    """Lệnh để đổi status ngay lập tức mà không cần restart"""
    # Chỉ chủ acc mới dùng được lệnh này
    if ctx.author.id != bot.user.id:
        return

    global current_status_text
    current_status_text = text_moi
    
    # Cập nhật status
    await bot.change_presence(activity=discord.Streaming(name=current_status_text, url=LINK_STREAM))
    
    # Xóa tin nhắn lệnh để đỡ rác (tùy chọn)
    try:
        await ctx.message.delete()
        print(f"[UPDATED] Đã đổi status thành: {text_moi}")
    except:
        pass

# --- CHẠY CHƯƠNG TRÌNH ---
if __name__ == "__main__":
    show_banner()
    
    # MENU NHẬP LIỆU
    print("1. Sử dụng mặc định ('Đang Livestream')")
    print("2. Nhập nội dung mới")
    choice = input("\n[?] Chọn (1/2): ")

    if choice == '2':
        current_status_text = input("[?] Nhập nội dung Status bạn muốn: ")
    else:
        current_status_text = "Đang Livestream"
        print(f"[*] Đã chọn mặc định: {current_status_text}")

    print("\n[*] Đang kết nối tới Discord...")
    
    try:
        bot.run(MY_TOKEN)
    except Exception as e:
        print(f"\n[❌] LỖI: {e}")
        print("Token không hợp lệ hoặc không có kết nối mạng.")
        input("Nhấn Enter để thoát...")