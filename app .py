import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")

# Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu 10 sinh viên
data = {
    "Ho_ten": [
        "An", "Bình", "Chi", "Dũng", "Hà",
        "Lan", "Minh", "Nam", "Phúc", "Trang"
    ],
    "Chuyen_can": [8.0, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Giua_ky":    [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.0],
    "Cuoi_ky":    [7.8, 8.3, 6.3, 9.2, 7.1, 5.6, 8.6, 6.7, 7.4, 9.5],
}
df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"]
    + 0.30 * df["Giua_ky"]
    + 0.50 * df["Cuoi_ky"]
).round(2)

conditions = [
    df["Tong_ket"] >= 8.5,
    df["Tong_ket"] >= 7.0,
    df["Tong_ket"] >= 5.0,
]
df["Xep_loai"] = np.select(conditions, ["Giỏi", "Khá", "Trung bình"], default="Yếu")

# Bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# Thống kê
diem_tb = df["Tong_ket"].mean()
sv_max = df.loc[df["Tong_ket"].idxmax()]
sv_min = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Ho_ten']} ({sv_max['Tong_ket']})")
c3.metric("Thấp nhất", f"{sv_min['Ho_ten']} ({sv_min['Tong_ket']})")
c4.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")

# Danh sách xổ xuống chọn sinh viên
st.subheader("Tra cứu chi tiết sinh viên")
selected_name = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == selected_name].iloc[0]

col_a, col_b, col_c, col_d, col_e = st.columns(5)
col_a.metric("Chuyên cần", sv["Chuyen_can"])
col_b.metric("Giữa kỳ", sv["Giua_ky"])
col_c.metric("Cuối kỳ", sv["Cuoi_ky"])
col_d.metric("Tổng kết", sv["Tong_ket"])
col_e.metric("Xếp loại", sv["Xep_loai"])

# Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)
st.pyplot(fig)

# Footer chữ nhỏ
st.markdown("---")
st.caption("Người tạo ứng dụng: Mai Thị Bảo Trinh — STT: 60 — MSSV: 049308003189")
