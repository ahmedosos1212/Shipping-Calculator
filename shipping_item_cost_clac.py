# from project_1.pdf_smart_processor import key
from ast import Tuple
import streamlit as st

st.header("Shipping Calculator")
item_cost = 0
with st.form(key="calc_form", border=False):
    with st.expander(width='stretch',label="Shipping Information", expanded=True):
        total_cost = st.number_input(required=True, label="Total Shipment Cost (EGP): ", min_value=0.0, value=None)
        total_shipping_price = st.number_input(required=True, label="Total Shipment Price (EGP): ", min_value=0.0 , value=None)
        total_ship_cost = st.number_input(required=True, label="Total Shipping Cost (EGP): ", min_value=0.0, value=None)
        total_customs_cost = st.number_input(required=True, label="Total Customs Cost (EGP): ", min_value=0.0, value=None)
        total_v = st.number_input(required=True, label="Total Volume ($m^3$): ", min_value=0.0, format="%.3f", value=None)
        total_w = st.number_input(required=True, label="Total Weight ($kg$): ", min_value=0.0, format="%.3f", value=None)

    with st.expander(width='stretch',label="Item Information", expanded=True):
        item_price = st.number_input(required=True, label="Item Original Price (EGP): ", min_value=0.0, value=None)
        item_v = st.number_input(required=True, label="Item Volume ($cm^3$): ", min_value=0.0, format="%.2f", value=None)
        item_w = st.number_input(required=True, label="Item Weight ($g$): ", min_value=0.0, format="%.2f", value=None)
    

    submit_form = st.form_submit_button("Calculate", type="primary", width='stretch')
    
    
def validate_form() -> tuple[bool, str]:
    fields = {
        "Total Cost": total_cost,
        "Total Shipping Price": total_shipping_price,
        "Total Shipping Cost": total_ship_cost,
        "Total Customs Cost": total_customs_cost,
        "Total Volume": total_v,
        "Total Weight": total_w,
        "Item Original Price": item_price,
        "Item Volume": item_v,
        "Item Weight": item_w,
    }

    # Check if any field is empty (None) or zero
    for field_name, value in fields.items():
        if value is None or value == 0:
            return False, f"Field '{field_name}' is required and cannot be empty or zero."

    # Prevent ZeroDivisionError in calculation
    if total_v <= 0 or total_w <= 0:
        return False, "Total Volume and Total Weight must be greater than zero."
    return True, ""
        
def calculate_item_cost():
    actual_cost = total_shipping_price + total_ship_cost + total_customs_cost 
    others = total_cost - actual_cost
    item_v_m3 = item_v / 1000000
    item_w_g = item_w / 1000

    item_v_weight = item_v_m3 / total_v
    item_w_weight = item_w_g / total_w

    item_ext_shipping_cost = total_ship_cost * item_v_weight
    item_customs_cost = total_customs_cost * item_w_weight

    item_other_costs = others * (item_v_weight * 0.8 + item_w_weight * 0.2)

    return item_price + item_ext_shipping_cost + item_customs_cost + item_other_costs

if submit_form:
    validation, msg = validate_form()
    if validation:
        item_cost = calculate_item_cost()
        st.info(body=f"Item Cost: {round(item_cost, ndigits=2)} EGP")
    else:
        item_cost = 0
        st.error(body=f"Error: {msg}")


