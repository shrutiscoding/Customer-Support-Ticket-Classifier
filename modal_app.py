
import sys
import modal

app = modal.App("customer-support-ticket-classifier")

image = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install_from_requirements("requirements.txt")
    .add_local_dir(
        ".",
        remote_path="/root/app",
        ignore=[".env", "venv", ".git", "__pycache__"]
    )
)

@app.function(
    image=image,
    secrets=[
        modal.Secret.from_name("ticket-classifier-secrets")
    ],
    max_containers=1
)
@modal.concurrent(max_inputs=100)
@modal.asgi_app()
def ui():

    sys.path.insert(0, "/root/app")

    from fastapi import FastAPI
    from gradio.routes import mount_gradio_app
    from gradio_app import demo

    return mount_gradio_app(
        app=FastAPI(),
        blocks=demo,
        path="/"
    )
