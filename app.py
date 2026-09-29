INTERFACE_HTML = r"""<!DOCTYPE html>
<html lang="en">

<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>FishVision AI</title>

<style>

/* =====================================================
   GLOBAL
===================================================== */

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

:root {
    --background: #06111e;
    --card: #0d1d2d;
    --card2: #10263a;
    --text: #f5fbff;
    --muted: #91a9ba;
    --cyan: #35d6c7;
    --blue: #4c8dff;
    --red: #ff6077;
    --border: rgba(255,255,255,0.09);
}

body {

    font-family: Arial, Helvetica, sans-serif;

    min-height: 100vh;

    color: var(--text);

    background:
        radial-gradient(
            circle at 10% 15%,
            rgba(53,214,199,0.13),
            transparent 30%
        ),
        radial-gradient(
            circle at 90% 80%,
            rgba(76,141,255,0.13),
            transparent 30%
        ),
        var(--background);

}


/* =====================================================
   WELCOME PAGE
===================================================== */

#welcomePage {

    min-height: 100vh;

    display: flex;

    align-items: center;

    justify-content: center;

    padding: 40px;

}


.welcome {

    width: 1100px;

    max-width: 100%;

    display: grid;

    grid-template-columns: 1fr 1fr;

    gap: 70px;

    align-items: center;

}


.welcome-visual {

    height: 450px;

    border-radius: 35px;

    display: flex;

    justify-content: center;

    align-items: center;

    background:
        linear-gradient(
            145deg,
            rgba(53,214,199,0.16),
            rgba(76,141,255,0.08)
        );

    border: 1px solid var(--border);

    box-shadow:
        0 30px 80px rgba(0,0,0,0.35);

}


.fish-symbol {

    font-size: 170px;

    animation: floating 4s ease-in-out infinite;

    filter:
        drop-shadow(
            0 20px 25px rgba(0,0,0,0.35)
        );

}


@keyframes floating {

    0%,100% {
        transform: translateY(0);
    }

    50% {
        transform: translateY(-18px);
    }

}


.ai-badge {

    display: inline-block;

    padding: 9px 15px;

    border-radius: 30px;

    color: var(--cyan);

    border: 1px solid rgba(53,214,199,0.3);

    letter-spacing: 2px;

    font-size: 11px;

    margin-bottom: 20px;

}


.welcome-content h1 {

    font-size: 75px;

    line-height: 0.95;

    margin-bottom: 20px;

}


.cyan {
    color: var(--cyan);
}


.welcome-content h2 {

    font-size: 24px;

    font-weight: normal;

    margin-bottom: 18px;

}


.welcome-content p {

    color: var(--muted);

    line-height: 1.8;

    max-width: 500px;

    margin-bottom: 32px;

}


.enter-button {

    border: none;

    background: var(--cyan);

    color: #041416;

    padding: 17px 27px;

    border-radius: 13px;

    font-weight: bold;

    letter-spacing: 1px;

    cursor: pointer;

    transition: 0.3s;

}


.enter-button:hover {

    transform: translateY(-4px);

    box-shadow:
        0 15px 35px rgba(53,214,199,0.25);

}


/* =====================================================
   MAIN PAGE
===================================================== */

#mainPage {

    display: none;

    min-height: 100vh;

}


.navbar {

    height: 78px;

    display: flex;

    align-items: center;

    justify-content: space-between;

    padding: 0 6%;

    border-bottom: 1px solid var(--border);

    background: rgba(6,17,30,0.82);

    backdrop-filter: blur(15px);

}


.logo {

    font-size: 24px;

    font-weight: bold;

}


.online {

    color: var(--muted);

    font-size: 12px;

    letter-spacing: 1px;

}


.online-dot {

    display: inline-block;

    width: 8px;

    height: 8px;

    border-radius: 50%;

    background: var(--cyan);

    box-shadow:
        0 0 12px var(--cyan);

    margin-right: 8px;

}


.dashboard {

    width: 1150px;

    max-width: 92%;

    margin: auto;

    padding: 55px 0;

}


.back-button {

    background: none;

    border: none;

    color: var(--muted);

    cursor: pointer;

    margin-bottom: 25px;

}


.heading small {

    color: var(--cyan);

    letter-spacing: 3px;

    font-size: 11px;

}


.heading h1 {

    font-size: 52px;

    margin: 12px 0;

}


.heading p {

    color: var(--muted);

    margin-bottom: 40px;

}


/* =====================================================
   CARDS
===================================================== */

.analysis-grid {

    display: grid;

    grid-template-columns: 1fr 1fr;

    gap: 25px;

}


.card {

    background:
        rgba(13,29,45,0.9);

    border: 1px solid var(--border);

    border-radius: 24px;

    padding: 28px;

    box-shadow:
        0 20px 60px rgba(0,0,0,0.2);

}


.card-heading {

    font-weight: bold;

    font-size: 17px;

    margin-bottom: 22px;

}


.number {

    color: var(--cyan);

    font-size: 12px;

    margin-right: 10px;

}


/* =====================================================
   INPUT METHOD BUTTONS
===================================================== */

.input-methods {

    display: grid;

    grid-template-columns: 1fr 1fr;

    gap: 12px;

    margin-bottom: 18px;

}


.method-button {

    padding: 13px;

    border-radius: 12px;

    border: 1px solid var(--border);

    background: var(--card2);

    color: var(--text);

    cursor: pointer;

    font-weight: bold;

    transition: 0.3s;

}


.method-button:hover {

    border-color: var(--cyan);

    color: var(--cyan);

}


.method-button.active {

    background:
        rgba(53,214,199,0.12);

    border-color: var(--cyan);

    color: var(--cyan);

}


/* =====================================================
   UPLOAD AREA
===================================================== */

.upload-area {

    height: 350px;

    border: 2px dashed rgba(53,214,199,0.3);

    border-radius: 20px;

    display: flex;

    justify-content: center;

    align-items: center;

    text-align: center;

    overflow: hidden;

    transition: 0.3s;

}


.upload-area.drag {

    border-color: var(--cyan);

    background:
        rgba(53,214,199,0.06);

}


.upload-content {

    padding: 20px;

}


.upload-icon {

    font-size: 55px;

    margin-bottom: 15px;

}


.upload-content h2 {

    font-size: 20px;

    margin-bottom: 10px;

}


.upload-content p {

    color: var(--muted);

    font-size: 14px;

    margin-bottom: 20px;

}


.upload-button {

    display: inline-block;

    padding: 13px 22px;

    border-radius: 11px;

    background: var(--card2);

    border: 1px solid var(--border);

    cursor: pointer;

    font-weight: bold;

    transition: 0.3s;

}


.upload-button:hover {

    color: var(--cyan);

    border-color: var(--cyan);

}


.file-types {

    display: block;

    color: #60798c;

    font-size: 11px;

    margin-top: 15px;

}


#imagePreview {

    display: none;

    width: 100%;

    height: 100%;

    object-fit: contain;

    border-radius: 15px;

}


/* =====================================================
   CAMERA
===================================================== */

#cameraArea {

    display: none;

    width: 100%;

    height: 100%;

    position: relative;

    background: #000;

}


#cameraVideo {

    width: 100%;

    height: 100%;

    object-fit: cover;

}


.camera-overlay {

    position: absolute;

    left: 0;

    right: 0;

    bottom: 15px;

    display: flex;

    justify-content: center;

    gap: 10px;

}


.camera-button {

    border: none;

    border-radius: 30px;

    padding: 12px 20px;

    cursor: pointer;

    font-weight: bold;

}


.capture-button {

    background: var(--cyan);

    color: #041416;

}


.close-camera-button {

    background: rgba(255,255,255,0.15);

    color: white;

    backdrop-filter: blur(10px);

}


#cameraCanvas {

    display: none;

}


/* =====================================================
   BUTTONS
===================================================== */

.analyze-button {

    width: 100%;

    margin-top: 20px;

    padding: 17px;

    border: none;

    border-radius: 13px;

    background: var(--cyan);

    color: #041416;

    font-weight: bold;

    letter-spacing: 1px;

    cursor: pointer;

    transition: 0.3s;

}


.analyze-button:hover:not(:disabled) {

    transform: translateY(-3px);

    box-shadow:
        0 12px 30px rgba(53,214,199,0.22);

}


.analyze-button:disabled {

    opacity: 0.35;

    cursor: not-allowed;

}


.reset-button {

    width: 100%;

    padding: 12px;

    border: none;

    background: none;

    color: var(--muted);

    cursor: pointer;

}


/* =====================================================
   RESULT
===================================================== */

.result-container {

    min-height: 440px;

    display: flex;

    justify-content: center;

    align-items: center;

}


.waiting {

    text-align: center;

    color: var(--muted);

}


.waiting-icon {

    font-size: 65px;

    margin-bottom: 15px;

}


.waiting h2 {

    color: white;

    margin-bottom: 8px;

}


#result {

    display: none;

    width: 100%;

}


.result-badge {

    display: inline-block;

    padding: 9px 15px;

    border-radius: 30px;

    color: var(--cyan);

    background: rgba(53,214,199,0.1);

    letter-spacing: 2px;

    font-size: 11px;

    font-weight: bold;

}


.result-badge.spoiled {

    color: var(--red);

    background:
        rgba(255,96,119,0.1);

}


#resultTitle {

    font-size: 38px;

    margin: 18px 0 32px;

}


.confidence-row {

    display: flex;

    justify-content: space-between;

    margin-bottom: 8px;

    margin-top: 18px;

}


.fresh-text {

    color: var(--cyan);

}


.spoiled-text {

    color: var(--red);

}


.progress {

    height: 11px;

    background: #1b2e40;

    border-radius: 20px;

    overflow: hidden;

}


.progress-value {

    height: 100%;

    width: 0%;

    border-radius: 20px;

    transition: width 1s ease;

}


#freshProgress {

    background: var(--cyan);

}


#spoiledProgress {

    background: var(--red);

}


.model-note {

    margin-top: 30px;

    padding: 15px;

    border-radius: 12px;

    background:
        rgba(255,255,255,0.035);

    color: var(--muted);

    font-size: 12px;

    line-height: 1.6;

}


#error {

    color: var(--red);

    font-size: 13px;

    text-align: center;

    margin-top: 10px;

}


/* =====================================================
   RESPONSIVE
===================================================== */

@media(max-width:850px) {

    .welcome {

        grid-template-columns: 1fr;

        gap: 35px;

    }


    .welcome-visual {

        height: 280px;

    }


    .fish-symbol {

        font-size: 110px;

    }


    .welcome-content h1 {

        font-size: 52px;

    }


    .analysis-grid {

        grid-template-columns: 1fr;

    }


    .heading h1 {

        font-size: 38px;

    }

}


@media(max-width:500px) {

    .input-methods {

        grid-template-columns: 1fr;

    }

}

</style>

</head>


<body>


<!-- =====================================================
     WELCOME PAGE
===================================================== -->

<section id="welcomePage">

    <div class="welcome">


        <div class="welcome-visual">

            <div class="fish-symbol">
                🐟
            </div>

        </div>


        <div class="welcome-content">

            <div class="ai-badge">
                ✦ ARTIFICIAL INTELLIGENCE
            </div>


            <h1>
                Fish<span class="cyan">Vision</span>
            </h1>


            <h2>
                Smart Fish Freshness Detection
            </h2>


            <p>
                An AI-powered image classification system
                that analyzes fish images and predicts
                whether the fish is fresh or spoiled.
            </p>


            <button
                class="enter-button"
                onclick="openSystem()"
            >

                ENTER SYSTEM
                &nbsp; →

            </button>

        </div>

    </div>

</section>



<!-- =====================================================
     MAIN PAGE
===================================================== -->

<section id="mainPage">


    <nav class="navbar">

        <div class="logo">

            🐟 Fish<span class="cyan">
                Vision AI
            </span>

        </div>


        <div class="online">

            <span class="online-dot"></span>

            AI MODEL ONLINE

        </div>

    </nav>



    <main class="dashboard">


        <button
            class="back-button"
            onclick="backHome()"
        >

            ← Back to Home

        </button>


        <div class="heading">

            <small>
                DEEP LEARNING ANALYSIS
            </small>


            <h1>

                Fish Freshness
                <span class="cyan">
                    Classifier
                </span>

            </h1>


            <p>
                Upload a fish image or use your device camera.
            </p>

        </div>



        <div class="analysis-grid">


            <!-- =================================================
                 INPUT CARD
            ================================================= -->

            <div class="card">


                <div class="card-heading">

                    <span class="number">
                        01
                    </span>

                    Fish Image Input

                </div>



                <!-- INPUT METHODS -->

                <div class="input-methods">

                    <button
                        id="uploadMethod"
                        class="method-button active"
                        onclick="showUpload()"
                    >

                        📁 Upload Image

                    </button>


                    <button
                        id="cameraMethod"
                        class="method-button"
                        onclick="openCamera()"
                    >

                        📷 Use Camera

                    </button>

                </div>



                <!-- =================================================
                     UPLOAD AREA
                ================================================= -->

                <div
                    class="upload-area"
                    id="uploadArea"
                >


                    <div
                        class="upload-content"
                        id="uploadContent"
                    >

                        <div class="upload-icon">
                            📷
                        </div>


                        <h2>
                            Upload Your Fish Image
                        </h2>


                        <p>
                            Select a JPG, JPEG or PNG
                            image from your computer.
                        </p>


                        <label
                            for="imageInput"
                            class="upload-button"
                        >

                            📁 Choose JPG Image

                        </label>


                        <input
                            type="file"
                            id="imageInput"
                            accept=".jpg,.jpeg,.png,image/jpeg,image/png"
                            hidden
                        >


                        <span class="file-types">

                            Supported:
                            JPG • JPEG • PNG

                        </span>

                    </div>



                    <!-- IMAGE PREVIEW -->

                    <img
                        id="imagePreview"
                        alt="Selected fish image"
                    >



                    <!-- =================================================
                         CAMERA AREA
                    ================================================= -->

                    <div id="cameraArea">


                        <video
                            id="cameraVideo"
                            autoplay
                            playsinline
                        ></video>


                        <div class="camera-overlay">

                            <button
                                class="camera-button capture-button"
                                onclick="capturePhoto()"
                            >

                                📸 Capture

                            </button>


                            <button
                                class="camera-button close-camera-button"
                                onclick="closeCamera()"
                            >

                                ✕ Close

                            </button>

                        </div>


                    </div>


                    <canvas
                        id="cameraCanvas"
                    ></canvas>

                </div>



                <!-- =================================================
                     ANALYZE BUTTON
                ================================================= -->

                <button
                    id="analyzeButton"
                    class="analyze-button"
                    disabled
                >

                    ✦
                    ANALYZE FRESHNESS
                    →

                </button>



                <!-- RESET -->

                <button
                    class="reset-button"
                    onclick="resetImage()"
                >

                    ↻ Reset Image

                </button>


                <div id="error"></div>


            </div>



            <!-- =================================================
                 RESULT CARD
            ================================================= -->

            <div class="card">


                <div class="card-heading">

                    <span class="number">
                        02
                    </span>

                    AI Analysis

                </div>



                <div class="result-container">


                    <!-- WAITING -->

                    <div
                        class="waiting"
                        id="waiting"
                    >

                        <div class="waiting-icon">
                            🐟
                        </div>


                        <h2>
                            Waiting for image
                        </h2>


                        <p>
                            Upload an image or capture
                            a photo to start AI analysis.
                        </p>

                    </div>



                    <!-- RESULT -->

                    <div id="result">


                        <div
                            id="resultBadge"
                            class="result-badge"
                        >

                            AI PREDICTION

                        </div>


                        <h2 id="resultTitle">
                            Fresh Fish
                        </h2>



                        <!-- FRESH -->

                        <div class="confidence-row">

                            <span>
                                Fresh
                            </span>


                            <strong
                                id="freshPercentage"
                                class="fresh-text"
                            >

                                0%

                            </strong>

                        </div>


                        <div class="progress">

                            <div
                                id="freshProgress"
                                class="progress-value"
                            ></div>

                        </div>



                        <!-- SPOILED -->

                        <div class="confidence-row">

                            <span>
                                Spoiled
                            </span>


                            <strong
                                id="spoiledPercentage"
                                class="spoiled-text"
                            >

                                0%

                            </strong>

                        </div>


                        <div class="progress">

                            <div
                                id="spoiledProgress"
                                class="progress-value"
                            ></div>

                        </div>



                        <div class="model-note">

                            ✦ The displayed percentages represent
                            the AI model's confidence for the
                            Fresh/Spoiled classification.

                        </div>


                    </div>

                </div>

            </div>

        </div>

    </main>

</section>



<script>


/* =====================================================
   VARIABLES
===================================================== */

let selectedFile = null;

let cameraStream = null;


const welcomePage =
    document.getElementById("welcomePage");


const mainPage =
    document.getElementById("mainPage");


const imageInput =
    document.getElementById("imageInput");


const imagePreview =
    document.getElementById("imagePreview");


const uploadContent =
    document.getElementById("uploadContent");


const uploadArea =
    document.getElementById("uploadArea");


const analyzeButton =
    document.getElementById("analyzeButton");


const waiting =
    document.getElementById("waiting");


const result =
    document.getElementById("result");


const errorBox =
    document.getElementById("error");


const cameraArea =
    document.getElementById("cameraArea");


const cameraVideo =
    document.getElementById("cameraVideo");


const cameraCanvas =
    document.getElementById("cameraCanvas");


const uploadMethod =
    document.getElementById("uploadMethod");


const cameraMethod =
    document.getElementById("cameraMethod");



/* =====================================================
   OPEN SYSTEM
===================================================== */

function openSystem() {

    welcomePage.style.display =
        "none";

    mainPage.style.display =
        "block";

}



/* =====================================================
   BACK HOME
===================================================== */

function backHome() {

    closeCamera();

    mainPage.style.display =
        "none";

    welcomePage.style.display =
        "flex";

}



/* =====================================================
   SHOW UPLOAD
===================================================== */

function showUpload() {

    closeCamera();


    uploadMethod.classList.add(
        "active"
    );


    cameraMethod.classList.remove(
        "active"
    );


    uploadContent.style.display =
        selectedFile
        ? "none"
        : "block";


    if (selectedFile) {

        imagePreview.style.display =
            "block";

    }

}



/* =====================================================
   IMAGE SELECT
===================================================== */

imageInput.addEventListener(
    "change",
    function() {

        if (this.files.length > 0) {

            handleImage(
                this.files[0]
            );

        }

    }
);



/* =====================================================
   HANDLE IMAGE
===================================================== */

function handleImage(file) {


    errorBox.textContent = "";


    if (!file.type.startsWith("image/")) {

        errorBox.textContent =
            "Please select a JPG, JPEG or PNG image.";

        return;

    }


    selectedFile = file;


    const reader =
        new FileReader();


    reader.onload =
        function(event) {


            imagePreview.src =
                event.target.result;


            imagePreview.style.display =
                "block";


            uploadContent.style.display =
                "none";


            cameraArea.style.display =
                "none";


            analyzeButton.disabled =
                false;

        };


    reader.readAsDataURL(file);

}



/* =====================================================
   OPEN CAMERA
===================================================== */

async function openCamera() {


    errorBox.textContent = "";


    uploadMethod.classList.remove(
        "active"
    );


    cameraMethod.classList.add(
        "active"
    );


    uploadContent.style.display =
        "none";


    imagePreview.style.display =
        "none";


    cameraArea.style.display =
        "block";


    analyzeButton.disabled =
        true;


    try {


        cameraStream =
            await navigator.mediaDevices.getUserMedia({

                video: {
                    facingMode: {
                        ideal: "environment"
                    }
                },

                audio: false

            });


        cameraVideo.srcObject =
            cameraStream;


    }

    catch(error) {


        cameraArea.style.display =
            "none";


        uploadContent.style.display =
            "block";


        cameraMethod.classList.remove(
            "active"
        );


        uploadMethod.classList.add(
            "active"
        );


        errorBox.textContent =
            "Camera access was denied or is not available. Please allow camera permission.";

    }

}



/* =====================================================
   CAPTURE PHOTO
===================================================== */

function capturePhoto() {


    if (!cameraStream) {

        return;

    }


    const width =
        cameraVideo.videoWidth;


    const height =
        cameraVideo.videoHeight;


    if (!width || !height) {

        errorBox.textContent =
            "Camera is not ready yet. Please wait a moment.";

        return;

    }


    cameraCanvas.width =
        width;


    cameraCanvas.height =
        height;


    const context =
        cameraCanvas.getContext(
            "2d"
        );


    context.drawImage(
        cameraVideo,
        0,
        0,
        width,
        height
    );


    cameraCanvas.toBlob(
        function(blob) {


            if (!blob) {

                errorBox.textContent =
                    "Could not capture the photo.";

                return;

            }


            selectedFile =
                new File(
                    [blob],
                    "camera_fish.jpg",
                    {
                        type: "image/jpeg"
                    }
                );


            imagePreview.src =
                URL.createObjectURL(
                    selectedFile
                );


            imagePreview.style.display =
                "block";


            cameraArea.style.display =
                "none";


            stopCamera();


            analyzeButton.disabled =
                false;


            errorBox.textContent =
                "";


            cameraMethod.classList.remove(
                "active"
            );


            uploadMethod.classList.add(
                "active"
            );


        },
        "image/jpeg",
        0.92
    );

}



/* =====================================================
   CLOSE CAMERA
===================================================== */

function closeCamera() {


    stopCamera();


    cameraArea.style.display =
        "none";


    if (!selectedFile) {

        uploadContent.style.display =
            "block";

    }


    cameraMethod.classList.remove(
        "active"
    );


    uploadMethod.classList.add(
        "active"
    );

}



/* =====================================================
   STOP CAMERA
===================================================== */

function stopCamera() {


    if (cameraStream) {


        cameraStream
            .getTracks()
            .forEach(
                function(track) {

                    track.stop();

                }
            );


        cameraStream = null;


        cameraVideo.srcObject =
            null;

    }

}



/* =====================================================
   DRAG AND DROP
===================================================== */

uploadArea.addEventListener(
    "dragover",
    function(event) {

        event.preventDefault();


        uploadArea.classList.add(
            "drag"
        );

    }
);


uploadArea.addEventListener(
    "dragleave",
    function() {

        uploadArea.classList.remove(
            "drag"
        );

    }
);


uploadArea.addEventListener(
    "drop",
    function(event) {

        event.preventDefault();


        uploadArea.classList.remove(
            "drag"
        );


        if (
            event.dataTransfer.files.length
        ) {

            handleImage(
                event.dataTransfer.files[0]
            );

        }

    }
);



/* =====================================================
   ANALYZE
===================================================== */

analyzeButton.addEventListener(
    "click",
    async function() {


        if (!selectedFile) {

            return;

        }


        errorBox.textContent =
            "";


        analyzeButton.disabled =
            true;


        analyzeButton.textContent =
            "⏳ ANALYZING...";


        const formData =
            new FormData();


        formData.append(
            "image",
            selectedFile
        );


        try {


            const response =
                await fetch(
                    "/predict",
                    {
                        method: "POST",
                        body: formData
                    }
                );


            const data =
                await response.json();


            if (!response.ok) {

                throw new Error(
                    data.error ||
                    "Prediction failed."
                );

            }


            showResult(data);


        }

        catch(error) {


            errorBox.textContent =
                error.message;

        }


        finally {


            analyzeButton.disabled =
                false;


            analyzeButton.textContent =
                "✦ ANALYZE FRESHNESS →";

        }

    }
);



/* =====================================================
   SHOW RESULT
===================================================== */

function showResult(data) {


    waiting.style.display =
        "none";


    result.style.display =
        "block";


    const fresh =
        Number(data.fresh);


    const spoiled =
        Number(data.spoiled);



    document.getElementById(
        "freshPercentage"
    ).textContent =
        fresh.toFixed(2) + "%";



    document.getElementById(
        "spoiledPercentage"
    ).textContent =
        spoiled.toFixed(2) + "%";



    document.getElementById(
        "freshProgress"
    ).style.width =
        fresh + "%";



    document.getElementById(
        "spoiledProgress"
    ).style.width =
        spoiled + "%";



    const resultTitle =
        document.getElementById(
            "resultTitle"
        );


    const badge =
        document.getElementById(
            "resultBadge"
        );



    if (data.result === "Fresh") {


        resultTitle.textContent =
            "🟢 Fresh Fish";


        badge.textContent =
            "● FRESH";


        badge.classList.remove(
            "spoiled"
        );

    }

    else {


        resultTitle.textContent =
            "🔴 Spoiled Fish";


        badge.textContent =
            "● SPOILED";


        badge.classList.add(
            "spoiled"
        );

    }

}



/* =====================================================
   RESET
===================================================== */

function resetImage() {


    stopCamera();


    selectedFile =
        null;


    imageInput.value =
        "";


    imagePreview.src =
        "";


    imagePreview.style.display =
        "none";


    cameraArea.style.display =
        "none";


    uploadContent.style.display =
        "block";


    analyzeButton.disabled =
        true;


    waiting.style.display =
        "block";


    result.style.display =
        "none";


    document.getElementById(
        "freshProgress"
    ).style.width =
        "0%";


    document.getElementById(
        "spoiledProgress"
    ).style.width =
        "0%";


    errorBox.textContent =
        "";


    cameraMethod.classList.remove(
        "active"
    );


    uploadMethod.classList.add(
        "active"
    );

}


</script>

</body>

</html>"""


from flask import Flask, request, jsonify, render_template_string
import tensorflow as tf
import numpy as np
import io
import os

app = Flask(__name__)

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "models",
    "fish_freshness_efficientnetb0.keras"
)

model = tf.keras.models.load_model(MODEL_PATH)

CLASS_NAMES = ["Fresh", "NonFresh"]
IMG_SIZE = (224, 224)


@app.route("/")
def home():
    return render_template_string(INTERFACE_HTML)


@app.route("/predict", methods=["POST"])
def predict():
    if "image" not in request.files:
        return jsonify({
            "error": "No image was uploaded."
        }), 400

    uploaded_file = request.files["image"]

    if uploaded_file.filename == "":
        return jsonify({
            "error": "No image was selected."
        }), 400

    try:
        image_bytes = uploaded_file.read()

        image = tf.keras.utils.load_img(
            io.BytesIO(image_bytes),
            target_size=IMG_SIZE
        )

        image_array = tf.keras.utils.img_to_array(
            image
        )

        image_array = np.expand_dims(
            image_array,
            axis=0
        )

        prediction = model.predict(
            image_array,
            verbose=0
        )

        nonfresh_probability = float(
            prediction[0][0]
        )

        fresh_probability = (
            1.0 - nonfresh_probability
        )

        if fresh_probability >= nonfresh_probability:
            predicted_class = "Fresh"
        else:
            predicted_class = "NonFresh"

        return jsonify({
            "result": predicted_class,
            "fresh": round(
                fresh_probability * 100,
                2
            ),
            "spoiled": round(
                nonfresh_probability * 100,
                2
            ),
            "prediction": predicted_class,
            "fresh_probability": round(
                fresh_probability * 100,
                2
            ),
            "nonfresh_probability": round(
                nonfresh_probability * 100,
                2
            )
        })

    except Exception as error:
        print("Prediction error:", error)

        return jsonify({
            "error": "Could not process the image."
        }), 500


if __name__ == "__main__":
    print("======================================")
    print("Fish Freshness Detection")
    print("======================================")
    print("Open your browser at:")
    print("http://127.0.0.1:5000")
    print("======================================")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )