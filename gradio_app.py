
import gradio as gr
from classifier import classify_ticket


def process_ticket(ticket_text, channel):

    if not ticket_text or not ticket_text.strip():
        return (
            "Invalid Input",
            "Not Available",
            "Not Available",
            "Please enter a support ticket."
        )

    try:
        result = classify_ticket(
            ticket_text.strip(),
            channel
        )

        return (
            result["category"],
            result["priority"],
            result["routing_queue"],
            result["response_draft"]
        )

    except Exception:
        return (
            "Error",
            "Not Available",
            "Not Available",
            "Unable to process the ticket. Please try again."
        )


with gr.Blocks(
    title="Customer Support Ticket Classifier",
    theme=gr.themes.Soft()
) as demo:

    gr.Markdown(
        """
        # Customer Support Ticket Classifier

        ### AI-powered ticket classification using Google Gemini

        Enter a customer support ticket to identify its category,
        priority, routing queue and suggested response.
        """
    )

    with gr.Row():

        with gr.Column():

            ticket_input = gr.Textbox(
                label="Customer Ticket",
                placeholder="Enter your customer support issue...",
                lines=6
            )

            channel_input = gr.Dropdown(
                choices=["email", "chat", "phone", "web"],
                value="email",
                label="Ticket Channel"
            )

            classify_button = gr.Button(
                "Classify Ticket",
                variant="primary"
            )

        with gr.Column():

            category_output = gr.Textbox(
                label="Category"
            )

            priority_output = gr.Textbox(
                label="Priority"
            )

            routing_output = gr.Textbox(
                label="Routing Queue"
            )

            response_output = gr.Textbox(
                label="Suggested Response",
                lines=6
            )

    classify_button.click(
        fn=process_ticket,
        inputs=[ticket_input, channel_input],
        outputs=[
            category_output,
            priority_output,
            routing_output,
            response_output
        ]
    )


if __name__ == "__main__":
    demo.launch()
