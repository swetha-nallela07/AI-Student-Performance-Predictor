
import streamlit as st
import pandas as pd

from prediction import predict_performance
from utils import section_header, page_footer


def render_analytics():

    st.title("Performance Analytics")
    st.write(
        "Explore your academic performance and receive insights "
        "based on your learning details."
    )

    # =====================================
    # STUDENT PERFORMANCE PREDICTION
    # =====================================

    section_header(
        "Student Performance Prediction",
        "Enter your academic details to estimate your likely performance."
    )

    with st.form("prediction_form"):

        col1, col2 = st.columns(2)

        with col1:

            study_hours = st.number_input(
                "Daily Study Hours",
                min_value=0.0,
                max_value=24.0,
                value=2.0,
                step=0.5
            )

            attendance = st.number_input(
                "Attendance (%)",
                min_value=0.0,
                max_value=100.0,
                value=75.0,
                step=1.0
            )

        with col2:

            previous_score = st.number_input(
                "Previous Exam Score (%)",
                min_value=0.0,
                max_value=100.0,
                value=60.0,
                step=1.0
            )

            assignment_completion = st.number_input(
                "Assignment Completion (%)",
                min_value=0.0,
                max_value=100.0,
                value=70.0,
                step=1.0
            )

        submitted = st.form_submit_button(
            "Predict My Performance",
            use_container_width=True
        )

    # =====================================
    # GENERATE PREDICTION
    # =====================================

    if submitted:

        try:

            result = predict_performance(
                study_hours=study_hours,
                attendance=attendance,
                previous_score=previous_score,
                assignment_completion=assignment_completion
            )

            st.session_state["prediction_result"] = result

            st.session_state["last_prediction_input"] = {
                "study_hours": study_hours,
                "attendance": attendance,
                "previous_score": previous_score,
                "assignment_completion": assignment_completion
            }

            st.success("Performance prediction completed!")

        except FileNotFoundError:

            st.error(
                "Trained model not found. "
                "Please run train_model.py first."
            )

            return

        except ValueError as error:

            st.error(f"Invalid input: {error}")
            return

        except Exception as error:

            st.error(f"Prediction failed: {error}")
            return

    # =====================================
    # DISPLAY PREDICTION RESULTS
    # =====================================

    result = st.session_state.get("prediction_result")

    if result is not None:

        st.divider()

        section_header(
            "Prediction Results",
            "Your estimated academic performance."
        )

        prediction = result["prediction"]
        probabilities = result["probabilities"]

        # Predicted category
        st.markdown(
            f"""
            <div class="glass-card">
                <h2 style="color:#c4a5ff; text-align:center;">
                    {prediction}
                </h2>
                <p style="text-align:center; color:#ddd;">
                    Estimated Performance Category
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # =================================
        # PROBABILITY DISPLAY
        # =================================

        st.subheader("Performance Probability")

        if probabilities:

            probability_data = pd.DataFrame({
                "Performance": list(probabilities.keys()),
                "Probability": list(probabilities.values())
            })

            st.bar_chart(
                probability_data.set_index("Performance")
            )

            for category, probability in probabilities.items():

                st.write(
                    f"**{category}:** {float(probability):.2f}%"
                )

        else:

            st.info(
                "Probability information is not available "
                "for this model."
            )

        st.caption(
            "These values are model-estimated probabilities, "
            "not guaranteed outcomes."
        )

        st.divider()

        # =================================
        # STUDENT INPUT DETAILS
        # =================================

        section_header(
            "Your Academic Details",
            "Values used by the prediction model."
        )

        student_data = result["student_data"]

        st.dataframe(
            pd.DataFrame([student_data]),
            use_container_width=True,
            hide_index=True
        )

        # =================================
        # IMPROVEMENT SUGGESTIONS
        # =================================

        section_header(
            "Improvement Suggestions",
            "Practical suggestions based on your entered details."
        )

        suggestions = []

        if student_data["study_hours"] < 3:

            suggestions.append(
                "Try building a consistent daily study routine."
            )

        if student_data["attendance"] < 75:

            suggestions.append(
                "Improve class attendance and revise missed topics."
            )

        if student_data["previous_score"] < 60:

            suggestions.append(
                "Revise fundamental concepts and practise previous questions."
            )

        if student_data["assignment_completion"] < 80:

            suggestions.append(
                "Complete assignments on time to strengthen your understanding."
            )

        if not suggestions:

            suggestions.append(
                "Continue your current study routine and regularly revise your subjects."
            )

        for suggestion in suggestions:

            st.info(suggestion)

        st.caption(
            "These suggestions are rule-based recommendations, "
            "not generated by the machine-learning model."
        )

    else:

        st.info(
            "Enter your academic details above to view your first prediction."
        )

    page_footer()


