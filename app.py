import streamlit as st

st.set_page_config(page_title="Smart Finance Advisor", page_icon="💰")

st.title("💰 SMART FINANCE ADVISOR")
st.subheader("Ứng dụng quản lý tài chính cá nhân")

thu_nhap = st.number_input(
    "💵 Nhập thu nhập hàng tháng (VNĐ)",
    min_value=0,
    step=100000
)

st.markdown("## Chọn các khoản chi")

chi_phi = {}

if st.checkbox("🏠 Tiền thuê nhà"):
    chi_phi["Tiền thuê nhà"] = st.number_input("Nhập tiền thuê nhà", 0)

if st.checkbox("🍚 Ăn uống"):
    chi_phi["Ăn uống"] = st.number_input("Nhập tiền ăn uống", 0)

if st.checkbox("🚗 Đi lại"):
    chi_phi["Đi lại"] = st.number_input("Nhập tiền đi lại", 0)

if st.checkbox("🎬 Giải trí"):
    chi_phi["Giải trí"] = st.number_input("Nhập tiền giải trí", 0)

if st.checkbox("💰 Tiết kiệm"):
    chi_phi["Tiết kiệm"] = st.number_input("Nhập tiền tiết kiệm", 0)

if st.button("📊 Phân tích tài chính"):

    tong_chi = sum(chi_phi.values())

    st.header("KẾT QUẢ")

    st.write(f"**Thu nhập:** {thu_nhap:,.0f} VNĐ")
    st.write(f"**Tổng chi:** {tong_chi:,.0f} VNĐ")
    st.write(f"**Số dư:** {thu_nhap - tong_chi:,.0f} VNĐ")

    st.markdown("---")

    for ten, tien in chi_phi.items():
        if thu_nhap > 0:
            ty_le = tien / thu_nhap * 100
        else:
            ty_le = 0

        st.write(f"**{ten}**")
        st.write(f"Số tiền: {tien:,.0f} VNĐ")
        st.write(f"Tỷ lệ: {ty_le:.1f}%")

        if ten == "Tiền thuê nhà":
            if ty_le <= 30:
                st.success("✔ Hợp lý")
            else:
                st.error("❌ Quá cao")

        elif ten == "Ăn uống":
            if ty_le <= 15:
                st.success("✔ Hợp lý")
            else:
                st.warning("⚠ Nên giảm")

        elif ten == "Giải trí":
            if ty_le <= 10:
                st.success("✔ Hợp lý")
            else:
                st.warning("⚠ Chi quá nhiều")

        elif ten == "Tiết kiệm":
            if ty_le >= 20:
                st.success("✔ Rất tốt")
            else:
                st.warning("⚠ Nên tiết kiệm nhiều hơn")

    st.markdown("---")

    if tong_chi <= thu_nhap:
        st.success("🎉 Bạn đang quản lý tài chính khá tốt!")
    else:
        st.error("⚠ Chi tiêu vượt quá thu nhập!")
