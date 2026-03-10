import streamlit as st
import pandas as pd
from io import BytesIO

st.title("Customer Service Hours Aggregator")

uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx", "xls"])

if uploaded_file is not None:

    # Read Excel with headers in row 2
    df = pd.read_excel(uploaded_file, header=1)

    # Clean column names (remove spaces)
    df.columns = df.columns.str.strip()

    st.write("Preview of uploaded data")
    st.dataframe(df.head())

    if "Customer" in df.columns and "Service Hours" in df.columns:

        result = (
            df.groupby("Customer")["Service Hours"]
            .sum()
            .reset_index()
            .sort_values("Customer")
        )

        st.subheader("Total Service Hours per Customer")
        st.dataframe(result)

        # Create downloadable Excel
        output = BytesIO()
        with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
            result.to_excel(writer, index=False, sheet_name="Summary")

        output.seek(0)

        st.download_button(
            label="Download Output Excel",
            data=output,
            file_name="customer_service_hours_summary.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    else:
        st.error("Columns 'Customer' and 'Service Hours' not found.")