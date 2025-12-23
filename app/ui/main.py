import sys
import time
from pathlib import Path

# Ensure project root is in Python path (Streamlit-safe)
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

import streamlit as st
from app.evaluation.record import create_evaluation_record
from app.evaluation.logger import save_evaluation_record, update_evaluation_record
from app.llm.generator import MODEL_NAME, generate_content


# Streamlit app
def main():
    st.title("Brand Content Copilot")


    # Session State Initialization
    if "record_id" not in st.session_state:
        st.session_state.record_id = None
    if "record_data" not in st.session_state:
        st.session_state.record_data = None


    # User Input
    user_input = st.text_area(
        "What content do you want to generate?",
        placeholder="Example: Write a LinkedIn post for an AI startup..."
    )


    # Generate Button
    if st.button("Generate") and st.session_state.record_id is None:
        if not user_input.strip():
            st.warning("Please enter a request.")
            return
        
        st.write("Generating content...")


        # Measure latency
        start_time = time.time()
        output = generate_content(
            user_input=user_input,
            content_type="generic",
            brand_tone="default"
        )
        end_time = time.time()

        latency_time = int((end_time - start_time) * 1000)


        # Create evaluation record
        record = create_evaluation_record(
            user_input=user_input,
            content_type="generic",
            brand_tone="default",
            model_name=MODEL_NAME,
            generated_output=output,
            latency_ms=latency_time
        )
        

        # Save record & Store state        
        record_id = save_evaluation_record(record)
        st.session_state.record_id = record_id
        st.session_state.record_data = record


    # Show Generated Output
    if st.session_state.record_data is not None:
        st.markdown("### Generated Content")
        st.write(st.session_state.record_data["generation_info"]["generated_output"])

        # Feedback Section
        st.markdown("### Was this response helpful?")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("👍 Yes"):
                record = st.session_state.record_data
                record["feedback"]["rating"] = 1

                update_evaluation_record(
                    st.session_state.record_id,
                    record
                )

                st.success("Thanks for your feedback!")

        with col2:
            if st.button("👎 No"):
                record = st.session_state.record_data
                record["feedback"]["rating"] = 0

                update_evaluation_record(
                    st.session_state.record_id,
                    record
                )

                st.success("Feedback noted. We’ll improve!")


        # New Request Reset
        st.markdown("---")
        if st.button("New Request"):
            st.session_state.record_id = None
            st.session_state.record_data = None
            st.experimental_rerun()


if __name__ == "__main__":
    main()
