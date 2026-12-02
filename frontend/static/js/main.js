document.addEventListener("DOMContentLoaded", function () {
    // Mode switcher elements
    const tabUploadBtn = document.getElementById("tab-upload-btn");
    const tabCameraBtn = document.getElementById("tab-camera-btn");
    const uploadPanel = document.getElementById("upload-panel");
    const cameraPanel = document.getElementById("camera-panel");

    // File upload elements
    const fileInput = document.getElementById("crop-image-input");
    const dropZone = document.getElementById("upload-drop-zone");
    const imagePreview = document.getElementById("image-preview");

    // Camera elements
    const cameraStream = document.getElementById("camera-stream");
    const cameraCanvas = document.getElementById("camera-canvas");
    const cameraPreview = document.getElementById("camera-preview");
    const cameraError = document.getElementById("camera-error");
    const startCameraBtn = document.getElementById("start-camera-btn");
    const capturePhotoBtn = document.getElementById("capture-photo-btn");
    const retakePhotoBtn = document.getElementById("retake-photo-btn");
    const stopCameraBtn = document.getElementById("stop-camera-btn");

    // Form elements
    const analysisForm = document.getElementById("crop-analysis-form");
    const submitBtn = document.getElementById("submit-analysis-btn");
    const statusBox = document.getElementById("status-message-box");

    let currentMode = "upload"; // "upload" or "camera"
    let mediaStream = null;
    let capturedImageBlob = null;

    // --- Mode Tab Switching ---
    if (tabUploadBtn && tabCameraBtn) {
        tabUploadBtn.addEventListener("click", () => switchMode("upload"));
        tabCameraBtn.addEventListener("click", () => switchMode("camera"));
    }

    function switchMode(mode) {
        currentMode = mode;
        hideError();
        if (mode === "upload") {
            tabUploadBtn.classList.add("active");
            tabCameraBtn.classList.remove("active");
            uploadPanel.style.display = "block";
            cameraPanel.style.display = "none";
            stopCamera();
        } else {
            tabCameraBtn.classList.add("active");
            tabUploadBtn.classList.remove("active");
            uploadPanel.style.display = "none";
            cameraPanel.style.display = "block";
            if (!capturedImageBlob && !mediaStream) {
                startCamera();
            }
        }
    }

    // --- File Upload Logic ---
    if (dropZone && fileInput) {
        dropZone.addEventListener("click", () => fileInput.click());

        fileInput.addEventListener("change", function () {
            handleFileSelect(this.files[0]);
        });

        dropZone.addEventListener("dragover", (e) => {
            e.preventDefault();
            dropZone.style.borderColor = "#1b5e20";
        });

        dropZone.addEventListener("dragleave", () => {
            dropZone.style.borderColor = "#2e7d32";
        });

        dropZone.addEventListener("drop", (e) => {
            e.preventDefault();
            dropZone.style.borderColor = "#2e7d32";
            if (e.dataTransfer.files.length > 0) {
                fileInput.files = e.dataTransfer.files;
                handleFileSelect(e.dataTransfer.files[0]);
            }
        });
    }

    function handleFileSelect(file) {
        if (!file) return;

        const validTypes = ["image/jpeg", "image/jpg", "image/png", "image/webp"];
        if (!validTypes.includes(file.type)) {
            showError("Invalid file type. Please upload a genuine JPG, PNG, or WEBP leaf image.");
            fileInput.value = "";
            imagePreview.style.display = "none";
            return;
        }

        const reader = new FileReader();
        reader.onload = function (e) {
            imagePreview.src = e.target.result;
            imagePreview.style.display = "block";
        };
        reader.readAsDataURL(file);
        hideError();
    }

    // --- Live Camera Capture Logic ---
    if (startCameraBtn) {
        startCameraBtn.addEventListener("click", startCamera);
    }
    if (stopCameraBtn) {
        stopCameraBtn.addEventListener("click", stopCamera);
    }
    if (capturePhotoBtn) {
        capturePhotoBtn.addEventListener("click", captureSnapshot);
    }
    if (retakePhotoBtn) {
        retakePhotoBtn.addEventListener("click", () => {
            capturedImageBlob = null;
            cameraPreview.style.display = "none";
            retakePhotoBtn.style.display = "none";
            startCamera();
        });
    }

    async function startCamera() {
        if (cameraError) cameraError.style.display = "none";

        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
            showCameraError("Live camera access is not supported by your current browser or requires a secure context (HTTPS or localhost). Please use File Upload instead.");
            return;
        }

        try {
            const constraints = {
                video: {
                    facingMode: "environment",
                    width: { ideal: 1280 },
                    height: { ideal: 720 }
                },
                audio: false
            };

            mediaStream = await navigator.mediaDevices.getUserMedia(constraints);
            cameraStream.srcObject = mediaStream;
            cameraStream.style.display = "block";

            startCameraBtn.style.display = "none";
            capturePhotoBtn.style.display = "inline-block";
            stopCameraBtn.style.display = "inline-block";
            retakePhotoBtn.style.display = "none";
            cameraPreview.style.display = "none";
        } catch (err) {
            console.error("Camera access error:", err);
            let msg = "Could not activate camera. ";
            if (err.name === "NotAllowedError" || err.name === "PermissionDeniedError") {
                msg += "Camera permission was denied. Please allow camera permissions in your browser or switch to File Upload.";
            } else if (err.name === "NotFoundError" || err.name === "DevicesNotFoundError") {
                msg += "No camera device detected on this system. Please use File Upload.";
            } else {
                msg += err.message || "Please check device permissions.";
            }
            showCameraError(msg);
        }
    }

    function stopCamera() {
        if (mediaStream) {
            mediaStream.getTracks().forEach(track => track.stop());
            mediaStream = null;
        }
        if (cameraStream) {
            cameraStream.srcObject = null;
            cameraStream.style.display = "none";
        }
        if (startCameraBtn) startCameraBtn.style.display = "inline-block";
        if (capturePhotoBtn) capturePhotoBtn.style.display = "none";
        if (stopCameraBtn) stopCameraBtn.style.display = "none";
    }

    function captureSnapshot() {
        if (!mediaStream || !cameraStream.videoWidth) return;

        cameraCanvas.width = cameraStream.videoWidth;
        cameraCanvas.height = cameraStream.videoHeight;
        const ctx = cameraCanvas.getContext("2d");
        ctx.drawImage(cameraStream, 0, 0, cameraCanvas.width, cameraCanvas.height);

        cameraCanvas.toBlob(function (blob) {
            capturedImageBlob = blob;
            cameraPreview.src = URL.createObjectURL(blob);
            cameraPreview.style.display = "block";

            // Stop live stream after photo taken
            stopCamera();

            startCameraBtn.style.display = "none";
            capturePhotoBtn.style.display = "none";
            retakePhotoBtn.style.display = "inline-block";
            stopCameraBtn.style.display = "none";
        }, "image/jpeg", 0.95);
    }

    function showCameraError(msg) {
        if (cameraError) {
            cameraError.innerText = msg;
            cameraError.style.display = "block";
        }
    }

    // --- Form Submission & Unified Analysis ---
    if (analysisForm) {
        analysisForm.addEventListener("submit", async function (e) {
            e.preventDefault();

            const formData = new FormData(analysisForm);

            if (currentMode === "camera") {
                if (!capturedImageBlob) {
                    showError("Please snap a leaf photo using the camera before submitting.");
                    return;
                }
                // Attach captured blob as 'image'
                formData.set("image", capturedImageBlob, "camera_leaf_capture.jpg");
            } else {
                if (!fileInput.files || fileInput.files.length === 0) {
                    showError("Please select a crop image before submitting.");
                    return;
                }
            }

            submitBtn.disabled = true;
            submitBtn.innerText = "Analyzing Real Leaf & Computing Risk...";
            showInfo("Executing PyTorch MobileNetV2 inference and yield evaluation...");

            try {
                const csrfMeta = document.querySelector('meta[name="csrf-token"]');
                const csrfToken = csrfMeta ? csrfMeta.getAttribute('content') : (formData.get('csrf_token') || '');
                const headers = {};
                if (csrfToken) {
                    headers["X-CSRFToken"] = csrfToken;
                }

                const response = await fetch("/api/analyze", {
                    method: "POST",
                    headers: headers,
                    body: formData
                });

                const result = await response.json();

                if (response.ok && result.success) {
                    showSuccess("Analysis complete! Redirecting to results...");
                    setTimeout(() => {
                        window.location.href = `/results/${result.analysis_id}`;
                    }, 800);
                } else {
                    showError(result.error || "An error occurred during analysis.");
                    submitBtn.disabled = false;
                    submitBtn.innerText = "Run Precision Analysis";
                }
            } catch (err) {
                showError("Network or server connection failed: " + err.message);
                submitBtn.disabled = false;
                submitBtn.innerText = "Run Precision Analysis";
            }
        });
    }

    function showError(msg) {
        if (!statusBox) return;
        statusBox.style.display = "block";
        statusBox.className = "card badge-danger";
        statusBox.innerText = msg;
    }

    function showInfo(msg) {
        if (!statusBox) return;
        statusBox.style.display = "block";
        statusBox.className = "card badge-warning";
        statusBox.innerText = msg;
    }

    function showSuccess(msg) {
        if (!statusBox) return;
        statusBox.style.display = "block";
        statusBox.className = "card badge-success";
        statusBox.innerText = msg;
    }

    function hideError() {
        if (statusBox) statusBox.style.display = "none";
    }
});
