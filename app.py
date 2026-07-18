import streamlit as st

st.set_page_config(page_title="Smart Finance Advisor", page_icon="💰", layout="wide")

st.title("💰 SMART FINANCE ADVISOR")
st.markdown("### Ứng dụng tư vấn phân bổ tài chính cá nhân")

st.divider()

# =========================
# NHẬP THÔNG TIN
# =========================

name = st.text_input("👤 Họ và tên")

income = st.number_input(
    "💵 Thu nhập hàng tháng (VNĐ)",
    min_value=0,
    step=100000,
    value=0
)

rule = st.selectbox(
    "📚 Chọn phương pháp quản lý tài chính",
    [
        "Quy tắc 50-30-20",
        "Quy tắc 70-20-10",
        "Quy tắc 6 chiếc lọ"
    ]
)

st.info(f"Bạn đang sử dụng: **{rule}**")

st.divider()

st.subheader("📋 Chọn các khoản chi bạn đang có")

rent = st.checkbox("🏠 Tiền thuê nhà")
food = st.checkbox("🍚 Ăn uống")
electric = st.checkbox("💡 Điện")
water = st.checkbox("🚰 Nước")
internet = st.checkbox("🌐 Internet")
phone = st.checkbox("📱 Điện thoại")
transport = st.checkbox("🚌 Đi lại")
fuel = st.checkbox("⛽ Xăng xe")
study = st.checkbox("📚 Học tập")
insurance = st.checkbox("🛡️ Bảo hiểm")
saving = st.checkbox("💰 Tiết kiệm")
invest = st.checkbox("📈 Đầu tư")
entertainment = st.checkbox("🎬 Giải trí")
shopping = st.checkbox("🛍️ Mua sắm")
travel = st.checkbox("✈️ Du lịch")
other = st.checkbox("📦 Khác")

st.divider()

st.subheader("💵 Nhập số tiền")

expenses = {}

if rent:
    expenses["Tiền thuê nhà"] = st.number_input(
        "🏠 Tiền thuê nhà",
        min_value=0,
        step=100000,
        key="rent"
    )

if food:
    expenses["Ăn uống"] = st.number_input(
        "🍚 Ăn uống",
        min_value=0,
        step=100000,
        key="food"
    )

if electric:
    expenses["Điện"] = st.number_input(
        "💡 Điện",
        min_value=0,
        step=50000,
        key="electric"
    )

if water:
    expenses["Nước"] = st.number_input(
        "🚰 Nước",
        min_value=0,
        step=50000,
        key="water"
    )

if internet:
    expenses["Internet"] = st.number_input(
        "🌐 Internet",
        min_value=0,
        step=50000,
        key="internet"
    )

if phone:
    expenses["Điện thoại"] = st.number_input(
        "📱 Điện thoại",
        min_value=0,
        step=50000,
        key="phone"
    )

if transport:
    expenses["Đi lại"] = st.number_input(
        "🚌 Đi lại",
        min_value=0,
        step=100000,
        key="transport"
    )

if fuel:
    expenses["Xăng xe"] = st.number_input(
        "⛽ Xăng xe",
        min_value=0,
        step=100000,
        key="fuel"
    )

if study:
    expenses["Học tập"] = st.number_input(
        "📚 Học tập",
        min_value=0,
        step=100000,
        key="study"
    )

if insurance:
    expenses["Bảo hiểm"] = st.number_input(
        "🛡️ Bảo hiểm",
        min_value=0,
        step=100000,
        key="insurance"
    )

if saving:
    expenses["Tiết kiệm"] = st.number_input(
        "💰 Tiết kiệm",
        min_value=0,
        step=100000,
        key="saving"
    )

if invest:
    expenses["Đầu tư"] = st.number_input(
        "📈 Đầu tư",
        min_value=0,
        step=100000,
        key="invest"
    )

if entertainment:
    expenses["Giải trí"] = st.number_input(
        "🎬 Giải trí",
        min_value=0,
        step=100000,
        key="entertainment"
    )

if shopping:
    expenses["Mua sắm"] = st.number_input(
        "🛍️ Mua sắm",
        min_value=0,
        step=100000,
        key="shopping"
    )

if travel:
    expenses["Du lịch"] = st.number_input(
        "✈️ Du lịch",
        min_value=0,
        step=100000,
        key="travel"
    )

if other:
    expenses["Khác"] = st.number_input(
        "📦 Khác",
        min_value=0,
        step=100000,
        key="other"
    )

analyze = st.button("📊 Phân tích tài chính", use_container_width=True)
# =========================
# KHUYẾN NGHỊ THEO DANH MỤC
# =========================

recommend = {
    "Tiền thuê nhà": 30,
    "Ăn uống": 15,
    "Điện": 3,
    "Nước": 2,
    "Internet": 2,
    "Điện thoại": 3,
    "Đi lại": 10,
    "Xăng xe": 5,
    "Học tập": 10,
    "Bảo hiểm": 10,
    "Tiết kiệm": 20,
    "Đầu tư": 20,
    "Giải trí": 10,
    "Mua sắm": 10,
    "Du lịch": 5,
    "Khác": 5
}

# =========================
# PHÂN TÍCH
# =========================

if analyze:

    if income == 0:
        st.error("Vui lòng nhập thu nhập.")
        st.stop()

    total_expense = sum(expenses.values())
    balance = income - total_expense

    st.divider()

    st.header("📊 KẾT QUẢ PHÂN TÍCH")

    col1, col2, col3 = st.columns(3)

    col1.metric("💵 Thu nhập", f"{income:,.0f} VNĐ")
    col2.metric("💸 Tổng chi", f"{total_expense:,.0f} VNĐ")
    col3.metric("💰 Số dư", f"{balance:,.0f} VNĐ")

    st.divider()

    score = 100

    st.subheader("📋 Đánh giá từng khoản")

    for item, money in expenses.items():

        percent = money / income * 100

        st.write(f"### {item}")

        st.write(f"Số tiền: **{money:,.0f} VNĐ**")

        st.write(f"Tỷ lệ: **{percent:.1f}%**")

        if item == "Tiết kiệm":

            if percent >= 20:
                st.success("✅ Bạn tiết kiệm rất tốt.")
            else:
                st.warning("⚠ Nên tiết kiệm tối thiểu 20% thu nhập.")
                score -= 10

        elif item == "Đầu tư":

            if percent >= 10:
                st.success("✅ Có đầu tư cho tương lai.")
            else:
                st.info("💡 Có thể dành thêm tiền để đầu tư.")
                score -= 5

        else:

            limit = recommend[item]

            if percent <= limit:
                st.success(f"✅ Hợp lý (Khuyến nghị ≤ {limit}%)")

            else:

                st.error(
                    f"❌ Đang chi {percent:.1f}% (Khuyến nghị ≤ {limit}%)"
                )

                score -= 5

        st.divider()

    # ==========================
    # ĐÁNH GIÁ QUY TẮC
    # ==========================

    essential = 0
    wants = 0
    future = 0

    essential_items = [
        "Tiền thuê nhà",
        "Ăn uống",
        "Điện",
        "Nước",
        "Internet",
        "Điện thoại",
        "Đi lại",
        "Xăng xe",
        "Học tập",
        "Bảo hiểm"
    ]

    want_items = [
        "Giải trí",
        "Mua sắm",
        "Du lịch",
        "Khác"
    ]

    future_items = [
        "Tiết kiệm",
        "Đầu tư"
    ]

    for item, money in expenses.items():

        if item in essential_items:
            essential += money

        elif item in want_items:
            wants += money

        elif item in future_items:
            future += money

    essential_percent = essential / income * 100
    wants_percent = wants / income * 100
    future_percent = future / income * 100

    st.header("📚 Đánh giá theo phương pháp")

    st.write(f"Chi phí thiết yếu: **{essential_percent:.1f}%**")
    st.write(f"Chi tiêu mong muốn: **{wants_percent:.1f}%**")
    st.write(f"Tiết kiệm + Đầu tư: **{future_percent:.1f}%**")
        # ==========================
    # SO SÁNH THEO PHƯƠNG PHÁP
    # ==========================

    st.divider()

    if rule == "Quy tắc 50-30-20":

        st.subheader("📘 Quy tắc 50 - 30 - 20")

        st.write("• Thiết yếu: 50%")
        st.write("• Mong muốn: 30%")
        st.write("• Tiết kiệm + Đầu tư: 20%")

        if essential_percent <= 50:
            st.success("✅ Chi phí thiết yếu hợp lý")
        else:
            st.error("❌ Chi phí thiết yếu vượt 50%")
            score -= 10

        if wants_percent <= 30:
            st.success("✅ Chi tiêu mong muốn hợp lý")
        else:
            st.warning("⚠ Bạn nên giảm chi tiêu giải trí/mua sắm.")
            score -= 10

        if future_percent >= 20:
            st.success("✅ Bạn đã tiết kiệm đúng mục tiêu")
        else:
            st.warning("⚠ Bạn nên tăng tiết kiệm và đầu tư.")
            score -= 10

    elif rule == "Quy tắc 70-20-10":

        st.subheader("📘 Quy tắc 70 - 20 - 10")

        st.write("• Chi tiêu: 70%")
        st.write("• Tiết kiệm: 20%")
        st.write("• Đầu tư/Từ thiện: 10%")

        if total_expense / income * 100 <= 70:
            st.success("✅ Tổng chi tiêu hợp lý")
        else:
            st.error("❌ Tổng chi tiêu vượt 70%")
            score -= 10

        if future_percent >= 30:
            st.success("✅ Tiết kiệm và đầu tư rất tốt")
        else:
            st.warning("⚠ Nên dành nhiều hơn cho tiết kiệm và đầu tư.")
            score -= 10

    else:

        st.subheader("📘 Quy tắc 6 chiếc lọ")

        st.write("""
55% - Nhu cầu thiết yếu

10% - Tiết kiệm

10% - Đầu tư

10% - Giáo dục

10% - Hưởng thụ

5% - Cho đi
""")

        if essential_percent <= 55:
            st.success("✅ Nhu cầu thiết yếu hợp lý")
        else:
            st.error("❌ Chi phí thiết yếu vượt mức")
            score -= 10

        if "Tiết kiệm" not in expenses:
            st.warning("⚠ Bạn chưa có khoản tiết kiệm.")
            score -= 10

        if "Đầu tư" not in expenses:
            st.info("💡 Nên dành một phần thu nhập để đầu tư.")
            score -= 5

        if "Học tập" not in expenses:
            st.info("💡 Đầu tư cho giáo dục sẽ giúp tăng thu nhập trong tương lai.")

    # ==========================
    # ĐIỂM TÀI CHÍNH
    # ==========================

    if score < 0:
        score = 0

    st.divider()

    st.header("⭐ ĐIỂM QUẢN LÝ TÀI CHÍNH")

    st.metric("Điểm", f"{score}/100")

    if score >= 90:
        st.success("🌟 Xuất sắc! Bạn quản lý tài chính rất hiệu quả.")

    elif score >= 75:
        st.success("👍 Tốt! Bạn đang quản lý tài chính khá hợp lý.")

    elif score >= 60:
        st.warning("🙂 Khá. Bạn nên điều chỉnh một vài khoản chi.")

    else:
        st.error("⚠ Cần cải thiện cách quản lý tài chính.")

    # ==========================
    # GỢI Ý
    # ==========================

    st.divider()

    st.header("💡 Gợi ý cải thiện")

    if balance > 0:
        st.success(f"Bạn còn dư {balance:,.0f} VNĐ trong tháng.")

    else:
        st.error(f"Bạn đã chi vượt {-balance:,.0f} VNĐ.")

    for item, money in expenses.items():

        percent = money / income * 100

        if item == "Tiền thuê nhà" and percent > 30:
            st.write("🏠 Nên tìm nơi ở có chi phí thấp hơn nếu có thể.")

        elif item == "Ăn uống" and percent > 15:
            st.write("🍚 Có thể giảm ăn ngoài và tự nấu ăn nhiều hơn.")

        elif item == "Giải trí" and percent > 10:
            st.write("🎬 Nên giảm chi cho giải trí trong tháng tới.")

        elif item == "Mua sắm" and percent > 10:
            st.write("🛍️ Hạn chế mua sắm không cần thiết.")

        elif item == "Tiết kiệm" and percent < 20:
            st.write("💰 Nên tăng khoản tiết kiệm lên ít nhất 20% thu nhập.")

        elif item == "Đầu tư" and percent < 10:
            st.write("📈 Có thể dành một phần thu nhập để đầu tư dài hạn.")

    st.divider()

    st.header("📌 Kết luận")

    st.write(f"Cảm ơn **{name if name else 'bạn'}** đã sử dụng Smart Finance Advisor.")

    st.write("""
Ứng dụng này giúp bạn:

✅ Theo dõi tỷ lệ chi tiêu

✅ So sánh với các phương pháp quản lý tài chính phổ biến

✅ Đưa ra lời khuyên phù hợp

✅ Hình thành thói quen quản lý tài chính hiệu quả.
""")
