
import streamlit as st
import pandas as pd

from classifier import classify_ticket

st.set_page_config(
    page_title="Customer Support Ticket Classifier",
    page_icon="🎫",
    layout="wide"
)

st.title("🎫 Customer Support Ticket Classifier")

st.write(
    "An AI-powered application to classify customer support tickets, "
    "assign priority, route tickets, and generate response drafts."
)

st.divider()

st.subheader("Enter Customer Ticket")

with st.form("ticket_form"):

    channel = st.selectbox(
        "Select Channel",
        ["Email", "Web", "Chat"]
    )

    ticket_text = st.text_area(
        "Enter Ticket Description",
        placeholder="Example: I was charged twice for my subscription.",
        height=150
    )

    submitted = st.form_submit_button(
        "Classify Ticket",
        use_container_width=True
    )

if "history" not in st.session_state:
    st.session_state.history = []

if submitted:

    if not ticket_text.strip():
        st.warning("Please enter a ticket description.")

    else:
        try:
            with st.spinner("Analyzing ticket with Gemini AI..."):

                result = classify_ticket(
                    ticket_text,
                    channel.lower()
                )

            st.success("Ticket classified successfully!")

            st.divider()
            st.subheader("Classification Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Category",
                result["category"]
            )

            col2.metric(
                "Priority",
                result["priority"]
            )

            col3.metric(
                "Routing Queue",
                result["routing_queue"]
            )

            st.subheader("Generated Response Draft")

            st.text_area(
                "Response",
                value=result["response_draft"],
                height=130
            )

            st.session_state.history.append({
                "Channel": channel,
                "Ticket": ticket_text,
                "Category": result["category"],
                "Priority": result["priority"],
                "Routing Queue": result["routing_queue"]
            })

            st.subheader("Structured JSON Output")

            st.json(result)

        except Exception as e:
            st.error(f"Classification failed: {str(e)}")

st.divider()

st.subheader("Ticket Classification History")

if st.session_state.history:

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    csv_data = history_df.to_csv(index=False)

    st.download_button(
        "Download Ticket History (CSV)",
        data=csv_data,
        file_name="ticket_history.csv",
        mime="text/csv"
    )

else:
    st.info("No tickets classified yet.")
