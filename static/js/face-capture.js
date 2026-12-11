
document.addEventListener("DOMContentLoaded", function () {
    const video = document.getElementById("sampleVideo");
    const canvas = document.getElementById("sampleCanvas");

    const startButton = document.getElementById("sampleStart");
    const captureButton = document.getElementById("sampleCapture");
    const stopButton = document.getElementById("sampleStop");

    const placeholder = document.getElementById("samplePlaceholder");
    const status = document.getElementById("sampleStatus");
    const countElement = document.getElementById("sampleCount");

    const studentId = window.FACE_ATTEND_STUDENT_ID;

    let stream = null;
    let sampleCount = 0;
    let busy = false;

    startButton.addEventListener("click", async function () {
        try {
            stream = await navigator.mediaDevices.getUserMedia({
                video: {
                    facingMode: "user"
                },
                audio: false
            });

            video.srcObject = stream;
            placeholder.style.display = "none";

            startButton.disabled = true;
            captureButton.disabled = false;
            stopButton.disabled = false;

            status.textContent = "Camera ready. Capture a face sample.";

        } catch (error) {
            status.textContent =
                "Camera unavailable. Check browser permissions.";
        }
    });

    captureButton.addEventListener("click", async function () {
        if (!stream || busy || video.videoWidth === 0) {
            return;
        }

        busy = true;
        captureButton.disabled = true;

        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;

        const context = canvas.getContext("2d");
        context.drawImage(video, 0, 0);

        status.textContent = "Saving face sample...";

        canvas.toBlob(async function (blob) {
            if (!blob) {
                status.textContent = "Could not capture image.";
                busy = false;
                captureButton.disabled = false;
                return;
            }

            const formData = new FormData();
            formData.append("image", blob, "face-sample.jpg");

            try {
                const response = await fetch(
                    `/api/students/${studentId}/face-samples`,
                    {
                        method: "POST",
                        body: formData
                    }
                );

                const result = await response.json();

                status.textContent = result.message;

                if (result.success) {
                    sampleCount++;
                    countElement.textContent = sampleCount;
                }

            } catch (error) {
                status.textContent =
                    "Could not connect to the Face Attend server.";
            }

            busy = false;
            captureButton.disabled = false;

        }, "image/jpeg", 0.9);
    });

    stopButton.addEventListener("click", stopCamera);

    function stopCamera() {
        if (stream) {
            stream.getTracks().forEach(track => track.stop());
        }

        stream = null;
        video.srcObject = null;
        placeholder.style.display = "block";

        startButton.disabled = false;
        captureButton.disabled = true;
        stopButton.disabled = true;

        status.textContent = "Camera stopped.";
    }

    window.addEventListener("pagehide", stopCamera);
});
