import streamlit as st

with st.form('Order món'):
    # Đồ uống
    drinks = ('Cà phê sữa đá', 'Sinh tố bơ', 'Nước ép cam', 'Trà đào cam sả')
    option_drink = st.selectbox('Bạn muốn loại đồ uống gì?', drinks)
    nums_drink = st.slider('Số lượng đồ uống:', 0, 10, 0)

    # Đồ ăn nhẹ
    foods = ('Bánh mì pate', 'Bánh ngọt socola', 'Khoai tây chiên', 'Bánh flan')
    option_food = st.selectbox('Bạn muốn loại đồ ăn nào?', foods)
    nums_food = st.slider('Số lượng đồ ăn:', 0, 10, 0)

    # Hóa đơn
    bill = {
        'Đồ uống:': f"{option_drink} - {nums_drink} phần",
        'Đồ ăn:': f"{option_food} - {nums_food} phần"
    }

    submitted = st.form_submit_button("Xác nhận")
    if submitted:
        st.write('Bạn đã chọn:')
        for x, y in bill.items():
            st.write(x, y)

print_bill = st.checkbox('In hoá đơn')
if print_bill:
    ans = ''
    for x in bill:
        ans += str(x) + ' ' + str(bill[x]) + '\n'
    st.download_button('In hoá đơn', ans)