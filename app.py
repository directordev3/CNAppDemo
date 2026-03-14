import streamlit as st
import pandas as pd
from datetime import datetime

# තිරයේ සැකසුම්
st.set_page_config(page_title="CNApp - මධ්‍යම තවාන් පද්ධතිය", layout="wide", page_icon="🌱")

# Session State ආරම්භ කිරීම
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'last_uploaded_date' not in st.session_state:
    st.session_state.last_uploaded_date = None

# ==========================================
# 1. ලොග් වීමේ මොඩියුලය (Login)
# ==========================================
def show_login():
    st.title("🔐 මධ්‍යම තවාන් පද්ධතිය (CNApp)")
    st.write("කරුණාකර ඔබගේ මුරපදය ඇතුළත් කරන්න.")
    
    password = st.text_input("මුරපදය (Password)", type="password")
    
    if st.button("ඇතුල් වන්න (Login)"):
        if password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("මුරපදය වැරදියි! කරුණාකර නැවත උත්සාහ කරන්න.")

# ==========================================
# 2. ඉලක්ක කළමනාකරණ මොඩියුලය (Targets)
# ==========================================
def show_targets():
    st.header("🎯 1. ඉලක්ක (Targets)")
    st.write("කරුණාකර ඉලක්ක ඇතුළත් Excel ගොනුව (CN_Targets_...) මෙතැනින් ඇතුළත් කරන්න.")
    
    uploaded_file = st.file_uploader("Excel ගොනුව තෝරන්න", type=["xlsx"])
    
    if uploaded_file is not None:
        file_name = uploaded_file.name
        
        if not file_name.startswith("CN_Targets_"):
            st.error("❌ වැරදි ගොනුවකි! ගොනුවේ නම 'CN_Targets_' ලෙස ආරම්භ විය යුතුය.")
            return
            
        try:
            df = pd.read_excel(uploaded_file)
            df.columns = df.columns.str.strip()
            
            required_columns = ["බෝගය", "ප්‍රභේදය", "පැළ වර්ගය", "බඳුන් ප්‍රමාණය", "ඉලක්කය", "පැළ නිපදවිය යුතු දිනය"]
            actual_columns = list(df.columns)
            missing_cols = [col for col in required_columns if col not in actual_columns]
            
            if missing_cols:
                st.error(f"❌ Excel ගොනුවේ ආකෘතිය වැරදියි! පහත තීරු අඩුයි: {', '.join(missing_cols)}")
                st.info("අනිවාර්ය ආකෘතිය: බෝගය | ප්‍රභේදය | පැළ වර්ගය | බඳුන් ප්‍රමාණය | ඉලක්කය | පැළ නිපදවිය යුතු දිනය")
                return
                
            st.session_state.target_df = df
            # දත්ත ඇතුළත් කළ දිනය සහ වේලාව සටහන් කර ගැනීම
            st.session_state.last_uploaded_date = datetime.now().strftime("%Y-%m-%d %H:%M")
            
            st.success(f"✅ '{file_name}' සාර්ථකව පද්ධතියට ඇතුළත් කරන ලදී!")
            st.dataframe(df, use_container_width=True)
            
        except Exception as e:
            st.error(f"❌ ගොනුව කියවීමේදී දෝෂයක් මතු විය: {e}")
            
    else:
        if 'target_df' in st.session_state and st.session_state.last_uploaded_date:
            st.subheader(f"ඉලක්ක ({st.session_state.last_uploaded_date})")
            st.dataframe(st.session_state.target_df, use_container_width=True)

# ==========================================
# 3. සැලසුම් සහ අමුද්‍රව්‍ය මොඩියුලය (Planning)
# ==========================================
def show_planning():
    st.header("📅 2. අමුද්‍රව්‍ය අවශ්‍යතාවය සහ සපයාගැනීමේ සැලැස්ම")

    if 'target_df' not in st.session_state or st.session_state.target_df.empty:
        st.warning("කරුණාකර පළමුව 'ඉලක්ක (Targets)' තිරයෙන් ඉලක්ක පත්‍රිකාව ඇතුළත් කරන්න.")
        return

    rates_data = [
        ["ගම්මිරිස්", "දේශීය", "මුදුන් රිකිලි", "8x5", 1250, 1100, 0.2, 0.2, 0.2, 0.2],
        ["ගම්මිරිස්", "පැනියූර්", "මුදුන් රිකිලි", "8x5", 1250, 1100, 0.2, 0.2, 0.2, 0.2],
        ["ගම්මිරිස්", "ඩිංගිරාළ", "පඳුරු", "8x5", 1250, 1100, 0.2, 0.2, 0.2, 0.2],
        ["පුවක්", "දේශීය", "බීජ පැළ", "8x5", 1100, 1050, 0.25, 0.25, 0.25, 0],
        ["පුවක්", "රට", "බීජ පැළ", "8x5", 1100, 1050, 0.25, 0.25, 0.25, 0],
        ["සාදික්කා", "දේශීය", "බීජ පැළ", "10x12", 1150, 1050, 0.6, 0.6, 0.6, 0],
        ["සාදික්කා", "දේශීය", "බද්ධ පැළ", "10x12", 1250, 1050, 0.6, 0.6, 0.6, 0],
        ["කරාබුනැටි", "දේශීය", "බීජ පැළ", "8x5", 1200, 1050, 0.25, 0.25, 0.25, 0],
        ["කෝපි_ඇරබිකා", "ලක් පැරකුම්", "බීජ පැළ", "8x5", 1150, 1050, 0.25, 0.25, 0.25, 0],
        ["කෝපි_ඇරබිකා", "S9", "බීජ පැළ", "8x5", 1150, 1050, 0.25, 0.25, 0.25, 0],
        ["බුලත්", "දේශීය", "දඬු කැබලි", "8x5", 1200, 1100, 0.2, 0.2, 0.2, 0.2]
    ]
    rates_cols = ["බෝගය", "ප්‍රභේදය", "පැළ වර්ගය", "බඳුන් ප්‍රමාණය", "බීජ හෝ දඬු ප්‍රමාණය", "පොලිතින් බඳුන්", "මතුපිට පස් (කියුබ්)", "වැලි (කියුබ්)", "ගොම පොහොර (කියුබ්)", "කොහුබත් (කියුබ්)"]
    rates_df = pd.DataFrame(rates_data, columns=rates_cols)

    targets_df = st.session_state.target_df

    st.subheader("✨ අමුද්‍රව්‍ය අවශ්‍යතාවය")
    
    calculated_needs = []
    
    for index, row in targets_df.iterrows():
        match = rates_df[
            (rates_df["බෝගය"] == row["බෝගය"]) & 
            (rates_df["ප්‍රභේදය"] == row["ප්‍රභේදය"]) & 
            (rates_df["පැළ වර්ගය"] == row["පැළ වර්ගය"])
        ]
        
        if not match.empty:
            rate = match.iloc[0]
            target_qty = row["ඉලක්කය"]
            multiplier = target_qty / 1000.0
            
            req = {
                "බෝගය හා ප්‍රභේදය": f"{row['බෝගය']} ({row['ප්‍රභේදය']})",
                "ඉලක්කය": target_qty,
                "අවශ්‍ය බීජ/දඬු": int(rate["බීජ හෝ දඬු ප්‍රමාණය"] * multiplier),
                "පොලිතින්": int(rate["පොලිතින් බඳුන්"] * multiplier),
                "පස් (කියුබ්)": round(rate["මතුපිට පස් (කියුබ්)"] * multiplier, 2),
                "වැලි (කියුබ්)": round(rate["වැලි (කියුබ්)"] * multiplier, 2),
                "ගොම (කියුබ්)": round(rate["ගොම පොහොර (කියුබ්)"] * multiplier, 2),
                "කොහුබත් (කියුබ්)": round(rate["කොහුබත් (කියුබ්)"] * multiplier, 2)
            }
            calculated_needs.append(req)
        else:
            st.error(f"⚠️ '{row['බෝගය']} - {row['ප්‍රභේදය']} - {row['පැළ වර්ගය']}' සඳහා සම්මත අනුපාත පද්ධතියේ හමු නොවීය.")

    if calculated_needs:
        needs_df = pd.DataFrame(calculated_needs)
        st.dataframe(needs_df, use_container_width=True)
        
        st.markdown("---")
        st.subheader("📦 සපයාගැනීමේ සැලැස්ම (Supply Plan)")
        
        col_select1, col_select2 = st.columns(2)
        
        with col_select1:
            crop_to_plan = st.selectbox("1. සැලසුම් කිරීම සඳහා බෝගය තෝරන්න:", needs_df["බෝගය හා ප්‍රභේදය"])
            
        selected_row = needs_df[needs_df["බෝගය හා ප්‍රභේදය"] == crop_to_plan].iloc[0]
        
        material_mapping = {
            "බීජ හෝ දඬු": "අවශ්‍ය බීජ/දඬු",
            "පොලිතින් බඳුන්": "පොලිතින්",
            "මතුපිට පස්": "පස් (කියුබ්)",
            "වැලි": "වැලි (කියුබ්)",
            "ගොම පොහොර": "ගොම (කියුබ්)",
            "කොහුබත්": "කොහුබත් (කියුබ්)"
        }
        
        available_materials = [mat for mat, col in material_mapping.items() if selected_row[col] > 0]
        
        with col_select2:
            material_to_plan = st.selectbox("2. සැලසුම් කිරීම සඳහා අමුද්‍රව්‍ය තෝරන්න:", available_materials)
            
        req_column_name = material_mapping[material_to_plan]
        total_needed = selected_row[req_column_name]
        
        st.write(f"**{crop_to_plan}** සඳහා අවශ්‍ය මුළු **{material_to_plan}** ප්‍රමාණය: **{total_needed}**")
        
        # දෝෂ මඟහරවා ගැනීම සඳහා අමතර ආරක්ෂිත පියවරක් (Safety check)
        plan_key = f"plan_{crop_to_plan}_{req_column_name}"
        if plan_key not in st.session_state:
            st.session_state[plan_key] = pd.DataFrame(columns=["සපයාගන්නා ක්‍රමය", "ප්‍රමාණය", "ඉලක්කගත දිනය"])
        
        # Session State එකෙන් වගුව වෙනම විචල්‍යයකට ගැනීම (To avoid KeyError in Streamlit reruns)
        current_plan_df = st.session_state[plan_key]
        
        edited_df = st.data_editor(
            current_plan_df,
            num_rows="dynamic",
            column_config={
                "සපයාගන්නා ක්‍රමය": st.column_config.SelectboxColumn(
                    "සපයාගන්නා ක්‍රමය",
                    options=["තම තවානෙන්", "වෙනත් රජයේ තවාන් වලින්", "බාහිර ප්‍රසම්පාදන"],
                    required=True
                ),
                "ප්‍රමාණය": st.column_config.NumberColumn("ප්‍රමාණය (කියුබ්/ගණන)", required=True, min_value=0.01),
                "ඉලක්කගත දිනය": st.column_config.DateColumn("ඉලක්කගත දිනය", format="YYYY-MM-DD")
            },
            key=f"editor_{crop_to_plan}_{req_column_name}",
            use_container_width=True
        )
        
        total_planned = round(edited_df["ප්‍රමාණය"].sum(), 2) if not edited_df.empty else 0
        remaining = round(total_needed - total_planned, 2)
        
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"සැලසුම් කළ ප්‍රමාණය: **{total_planned}**")
        with col2:
            if remaining == 0 and total_planned > 0:
                st.success("✅ මුළු අවශ්‍යතාවයම සැලසුම් කර ඇත!")
            elif remaining > 0:
                st.warning(f"⚠️ තව **{remaining}** ක් සැලසුම් කිරීමට ඉතිරිව ඇත.")
            elif remaining < 0:
                st.error(f"❌ අවශ්‍යතාවයට වඩා **{abs(remaining)}** ක් වැඩියෙන් සැලසුම් කර ඇත!")
                
        if st.button("සැලැස්ම සුරකින්න (Save Plan)"):
            st.session_state[plan_key] = edited_df
            st.success(f"{crop_to_plan} හි {material_to_plan} සඳහා සැලැස්ම පද්ධතියේ සුරක්ෂිත විය!")

# ==========================================
# ප්‍රධාන පාලනකරු (Main Controller)
# ==========================================
if not st.session_state.logged_in:
    show_login()
else:
    st.sidebar.title("🌱 CNApp මෙනුව")
    menu_choice = st.sidebar.radio("පිටුව තෝරන්න:", ["🎯 ඉලක්ක (Targets)", "📅 සැලසුම් (Planning)"])
    
    st.sidebar.markdown("---")
    if st.sidebar.button("ඉවත් වන්න (Logout)"):
        st.session_state.logged_in = False
        st.rerun()
        
    if menu_choice == "🎯 ඉලක්ක (Targets)":
        show_targets()
    elif menu_choice == "📅 සැලසුම් (Planning)":
        show_planning()