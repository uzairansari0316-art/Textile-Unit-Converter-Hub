
import streamlit as st

st.set_page_config(
    page_title="Textile Unit Converter Hub",
    page_icon="🧵",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.main {
    background-color: #f5f8fc;
}
.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #123b65;
    text-align: center;
}
.sub-title {
    color: #55718e;
    text-align: center;
    font-size: 16px;
}
.result-box {
    background: #e6f2ff;
    padding: 22px;
    border-radius: 12px;
    border-left: 5px solid #1677c8;
    text-align: center;
}
.result-value {
    color: #07549a;
    font-size: 32px;
    font-weight: bold;
}
.small-note {
    color: #64748b;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🧵 Textile Unit Converter Hub</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">An All-in-One Unit Conversion Tool for Textile Engineering</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# ---------------- CONVERSION DATA ----------------

CATEGORIES = {
    "Fabric GSM": {
        "units": ["GSM (g/m²)", "oz/yd²"],
        "factors": {
            "GSM (g/m²)": 1.0,
            "oz/yd²": 33.9057474
        },
        "formula": "1 oz/yd² = 33.9057474 GSM"
    },

    "Fabric Length": {
        "units": ["Meter", "Yard", "Kilometer", "Mile"],
        "factors": {
            "Meter": 1.0,
            "Yard": 0.9144,
            "Kilometer": 1000.0,
            "Mile": 1609.344
        },
        "formula": "1 Yard = 0.9144 Meter"
    },

    "Fabric Dimensions": {
        "units": ["Inch", "Centimeter", "Millimeter", "Foot"],
        "factors": {
            "Inch": 2.54,
            "Centimeter": 1.0,
            "Millimeter": 0.1,
            "Foot": 30.48
        },
        "formula": "1 Inch = 2.54 Centimeters"
    },

    "Textile Weight": {
        "units": ["Gram", "Kilogram", "Milligram", "Pound", "Ounce"],
        "factors": {
            "Gram": 1.0,
            "Kilogram": 1000.0,
            "Milligram": 0.001,
            "Pound": 453.59237,
            "Ounce": 28.349523125
        },
        "formula": "1 Kilogram = 1000 Grams"
    },

    "Yarn Count": {
        "units": ["Tex", "Denier", "Dtex", "Ne (Cotton)"],
        "factors": None,
        "formula": "Tex = 590.5 / Ne (Cotton)"
    }
}

# ---------------- CONVERSION FUNCTIONS ----------------

def convert_units(value, category, from_unit, to_unit):

    if category == "Yarn Count":

        # Convert source value into Tex
        if from_unit == "Tex":
            tex = value
        elif from_unit == "Denier":
            tex = value / 9
        elif from_unit == "Dtex":
            tex = value / 10
        elif from_unit == "Ne (Cotton)":
            tex = 590.5 / value
        else:
            raise ValueError("Unsupported yarn count unit")

        # Convert Tex into target unit
        if to_unit == "Tex":
            return tex
        elif to_unit == "Denier":
            return tex * 9
        elif to_unit == "Dtex":
            return tex * 10
        elif to_unit == "Ne (Cotton)":
            return 590.5 / tex

    else:
        factors = CATEGORIES[category]["factors"]

        # Convert source to base unit
        base_value = value * factors[from_unit]

        # Convert base unit to target
        return base_value / factors[to_unit]


# ---------------- SIDEBAR ----------------

st.sidebar.title("🧵 Converter Menu")

category = st.sidebar.selectbox(
    "Select Conversion Category",
    list(CATEGORIES.keys())
)

st.sidebar.divider()

st.sidebar.markdown("### About This App")
st.sidebar.write(
    "This application helps textile engineering "
    "students and professionals convert common "
    "textile measurement units easily."
)

st.sidebar.markdown("### Developed For")
st.sidebar.write("Textile Engineering Students")

# ---------------- MAIN CONVERTER ----------------

st.subheader("🔄 Unit Conversion")

col1, col2 = st.columns(2)

units = CATEGORIES[category]["units"]

with col1:
    st.markdown("**From Unit**")
    from_unit = st.selectbox(
        "Select source unit",
        units,
        key="from_unit"
    )

with col2:
    st.markdown("**To Unit**")
    to_unit = st.selectbox(
        "Select target unit",
        units,
        index=1 if len(units) > 1 else 0,
        key="to_unit"
    )

value = st.number_input(
    "Enter Value",
    min_value=0.000001,
    value=100.0,
    step=1.0,
    format="%.6f"
)

if st.button("🚀 Convert Now", type="primary", use_container_width=True):

    try:
        result = convert_units(
            value,
            category,
            from_unit,
            to_unit
        )

        st.session_state["conversion_result"] = (
            value, from_unit, to_unit, result, category
        )

    except (ValueError, ZeroDivisionError):
        st.error("Please enter a valid positive value.")

if "conversion_result" in st.session_state:

    old_value, old_from, old_to, result, old_category = (
        st.session_state["conversion_result"]
    )

    if old_category == category:

        st.write("")
        st.markdown("### ✅ Conversion Result")

        st.markdown(
            f"""
            <div class="result-box">
                <div style="font-size:17px;color:#365b7d;">
                    {old_value:g} {old_from} =
                </div>
                <div class="result-value">
                    {result:,.6f}
                </div>
                <div style="font-size:17px;color:#365b7d;">
                    {old_to}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")
        st.success(
            f"Successfully converted {old_from} into {old_to}."
        )

# ---------------- FORMULA SECTION ----------------

st.divider()
st.subheader("📘 Conversion Formula")

st.info(CATEGORIES[category]["formula"])

if category == "Fabric GSM":
    st.latex(
        r"\text{oz/yd}^2 = \frac{\text{GSM}}{33.9057474}"
    )

elif category == "Fabric Length":
    st.latex(
        r"\text{Meters} = \text{Yards} \times 0.9144"
    )

elif category == "Fabric Dimensions":
    st.latex(
        r"\text{Centimeters} = \text{Inches} \times 2.54"
    )

elif category == "Textile Weight":
    st.latex(
        r"\text{Kilograms} = \frac{\text{Grams}}{1000}"
    )

elif category == "Yarn Count":
    st.latex(
        r"\text{Tex} = \frac{590.5}{Ne}"
    )
    st.latex(
        r"\text{Denier} = 9 \times \text{Tex}"
    )

# ---------------- QUICK REFERENCE ----------------

st.divider()
st.subheader("📋 Quick Textile Conversion Reference")

reference_data = {
    "Conversion": [
        "1 Inch",
        "1 Yard",
        "1 Meter",
        "1 Kilogram",
        "1 Pound",
        "1 oz/yd²",
        "1 Denier",
        "1 Tex",
        "1 Dtex"
    ],
    "Equivalent": [
        "2.54 cm",
        "0.9144 m",
        "1.09361 yards",
        "1000 grams",
        "453.592 grams",
        "33.9057 GSM",
        "1/9 Tex",
        "9 Denier",
        "0.1 Tex"
    ]
}

st.table(reference_data)

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <div style="text-align:center;color:#64748b;">
        <b>Textile Unit Converter Hub</b><br>
        Designed for Textile Engineering Education<br>
        Streamlit Web Application
    </div>
    """,
    unsafe_allow_html=True
)
