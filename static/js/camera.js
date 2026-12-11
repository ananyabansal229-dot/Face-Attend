
document.addEventListener("DOMContentLoaded", function () {
    const video = document.getElementById("cameraVideo");
    const canvas = document.getElementById("cameraCanvas");

    const startButton = document.getElementById("startCamera");
    const stopButton = document.getElementById("stopCamera");
    const captureButton = document.getElementById("captureAttendance");

    const placeholder = document.getElementById("cameraPlaceholder");
    const status = document.getElementById("recognitionStatus");
    const details = document.getElementById("recognitionDetails");

    if (!video || !canvas) {
        return;
    }

    let cameraStream = null;

    startButton.addEventListener("click", async function () {
        try {
            cameraStream = await navigator.mediaDevices.getUserMedia({
                video: true,
                audio: false
            });

            video.srcObject = cameraStream;
            placeholder.style.display = "none";

            startButton.disabled = true;
            stopButton.disabled = false;
            captureButton.disabled = false;

            status.textContent = "Camera is running.";
            details.textContent = "Ready to capture a face.";

        } catch (error) {
            status.textContent = "Camera access unavailable.";
            details.textContent =
                "Please allow camera permission and try again.";
        }
    });

    stopButton.addEventListener("click", function () {
        stopCamera();
    });

    function stopCamera() {
        if (cameraStream) {
            cameraStream.getTracks().forEach(function (track) {
                track.stop();
            });
        }

        cameraStream = null;
        video.srcObject = null;
        placeholder.style.display = "block";

        startButton.disabled = false;
        stopButton.disabled = true;
        captureButton.disabled = true;

        status.textContent = "Camera stopped.";
        details.textContent = "Start the camera when you are ready.";
    }

    captureButton.addEventListener("click", async function () {
        if (!cameraStream || video.videoWidth === 0) {
            status.textContent = "Camera is not ready.";
            return;
        }

        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;

        const context = canvas.getContext("2d");
        context.drawImage(video, 0, 0);

        status.textContent = "Processing image...";
        details.textContent = "Please wait.";

        canvas.toBlob(async function (blob) {
            if (!blob) {
                status.textContent = "Could not capture image.";
                return;
            }

            const formData = new FormData();
            formData.append("image", blob, "camera.jpg");

            try {
                const response = await fetch("/api/recognise", {
                    method: "POST",
                    body: formData
                });

                const result = await response.json();

                status.textContent = result.message;

                if (result.student) {
                    details.textContent =
                        "Student: " + result.student +
                        " | Roll Number: " + result.roll_number;
                } else {
                    details.textContent =
                        "No student attendance was recorded.";
                }

            } catch (error) {
                status.textContent = "Could not contact the server.";
                details.textContent =
                    "Check whether the Face Attend application is running.";
            }
        }, "image/jpeg", 0.9);
    });

    window.addEventListener("beforeunload", stopCamera);
});
