import React, { Suspense, useEffect } from "react";
import { Canvas } from "@react-three/fiber";
import {
  OrbitControls,
  useGLTF,
  Center,
  Html,
} from "@react-three/drei";

import "./App.css";

const API_BASE = "http://127.0.0.1:8000";

/* =========================================================
   3D MODEL
   ========================================================= */

function Model({ url }) {
  const { scene } = useGLTF(url);

  useEffect(() => {
    console.log("OMNI3D: GLB loaded successfully");
    console.log("MODEL SCENE:", scene);
  }, [scene]);

  return (
    <Center
      top
      bottom
      front
      cacheKey={url}
    >
      <primitive
        object={scene}
        scale={1}
      />
    </Center>
  );
}

/* =========================================================
   LOADING UI
   ========================================================= */

function ModelLoading() {
  return (
    <Html center>
      <div
        style={{
          color: "#ffffff",
          background: "rgba(10, 12, 18, 0.96)",
          padding: "22px 28px",
          borderRadius: "14px",
          fontFamily: "Arial, sans-serif",
          textAlign: "center",
          minWidth: "260px",
          border: "1px solid rgba(255,255,255,0.12)",
          boxShadow: "0 20px 60px rgba(0,0,0,0.45)",
        }}
      >
        <div
          style={{
            width: "32px",
            height: "32px",
            border: "3px solid #3b3f48",
            borderTop: "3px solid #ffffff",
            borderRadius: "50%",
            margin: "0 auto 14px",
            animation: "omni3d-spin 1s linear infinite",
          }}
        />

        <strong
          style={{
            display: "block",
            fontSize: "15px",
          }}
        >
          Loading 3D model...
        </strong>

        <div
          style={{
            marginTop: "7px",
            fontSize: "12px",
            opacity: 0.6,
          }}
        >
          Loading Tripo H3.1 GLB
        </div>

        <div
          style={{
            marginTop: "5px",
            fontSize: "11px",
            opacity: 0.4,
          }}
        >
          This may take a few seconds
        </div>
      </div>
    </Html>
  );
}

/* =========================================================
   VIEWER ERROR UI
   ========================================================= */

class ModelErrorBoundary extends React.Component {
  constructor(props) {
    super(props);

    this.state = {
      hasError: false,
      error: null,
    };
  }

  static getDerivedStateFromError(error) {
    return {
      hasError: true,
      error,
    };
  }

  componentDidCatch(error, info) {
    console.error(
      "OMNI3D 3D VIEWER ERROR:",
      error
    );

    console.error(
      "OMNI3D COMPONENT INFO:",
      info
    );
  }

  render() {
    if (this.state.hasError) {
      return (
        <Html center>
          <div
            style={{
              width: "360px",
              padding: "24px",
              color: "#ff7777",
              background: "rgba(15,10,12,0.96)",
              borderRadius: "14px",
              border: "1px solid rgba(255,80,80,0.25)",
              textAlign: "center",
              fontFamily: "Arial, sans-serif",
            }}
          >
            <div
              style={{
                fontSize: "30px",
                marginBottom: "10px",
              }}
            >
              ⚠
            </div>

            <h3
              style={{
                margin: "0 0 10px",
                color: "#ff8585",
              }}
            >
              3D viewer failed
            </h3>

            <p
              style={{
                fontSize: "12px",
                opacity: 0.75,
                lineHeight: 1.5,
                wordBreak: "break-word",
              }}
            >
              {this.state.error?.message ||
                "Unable to display the GLB model."}
            </p>

            <p
              style={{
                fontSize: "11px",
                opacity: 0.45,
                marginTop: "12px",
              }}
            >
              The Tripo reconstruction itself may still
              have completed successfully.
            </p>
          </div>
        </Html>
      );
    }

    return this.props.children;
  }
}

/* =========================================================
   3D VIEWER
   ========================================================= */

function Viewer({ modelUrl }) {
  return (
    <div
      className="viewer"
      style={{
        position: "relative",
        width: "100%",
        height: "600px",
        minHeight: "500px",
        background: "#090b10",
        borderRadius: "16px",
        overflow: "hidden",
      }}
    >
      <Canvas
        camera={{
          position: [4, 2.5, 6],
          fov: 45,
          near: 0.01,
          far: 2000,
        }}
        dpr={1}
        gl={{
          antialias: true,
          alpha: false,
          powerPreference: "high-performance",
        }}
        onCreated={({ gl }) => {
          console.log(
            "OMNI3D: WebGL renderer created"
          );

          console.log(
            "OMNI3D: WebGL renderer:",
            gl
          );
        }}
        onError={(error) => {
          console.error(
            "OMNI3D CANVAS ERROR:",
            error
          );
        }}
      >
        <color
          attach="background"
          args={["#090b10"]}
        />

        {/* =================================================
            LIGHTING
            ================================================= */}

        <ambientLight intensity={1.8} />

        <directionalLight
          position={[5, 8, 5]}
          intensity={3}
        />

        <directionalLight
          position={[-5, 4, -5]}
          intensity={1.5}
        />

        <directionalLight
          position={[0, 2, 8]}
          intensity={1.5}
        />

        {/* =================================================
            MODEL
            ================================================= */}

        <Suspense fallback={<ModelLoading />}>
          <ModelErrorBoundary>
            <Model url={modelUrl} />
          </ModelErrorBoundary>
        </Suspense>

        {/* =================================================
            CONTROLS
            ================================================= */}

        <OrbitControls
          makeDefault
          enableDamping
          dampingFactor={0.08}
          enablePan={true}
          enableZoom={true}
          minDistance={0.5}
          maxDistance={100}
          rotateSpeed={0.7}
          zoomSpeed={0.8}
          panSpeed={0.8}
        />
      </Canvas>

      <div className="viewer-help">
        Drag to rotate • Scroll to zoom • Right-drag to pan
      </div>
    </div>
  );
}

/* =========================================================
   MAIN APP
   ========================================================= */

function App() {
  const [selectedFile, setSelectedFile] =
    React.useState(null);

  const [projectId, setProjectId] =
    React.useState(null);

  const [projectName, setProjectName] =
    React.useState("");

  const [status, setStatus] =
    React.useState("idle");

  const [statusMessage, setStatusMessage] =
    React.useState("");

  const [modelUrl, setModelUrl] =
    React.useState(null);

  const [previewUrl, setPreviewUrl] =
    React.useState(null);

  const [error, setError] =
    React.useState("");

  const [progress, setProgress] =
    React.useState(0);

  /* =======================================================
     FILE SELECTION
     ======================================================= */

  const handleFileChange = (event) => {
    const file =
      event.target.files?.[0];

    if (!file) {
      return;
    }

    console.log(
      "OMNI3D SELECTED FILE:",
      file
    );

    setSelectedFile(file);

    setProjectName(
      file.name.replace(
        /\.[^/.]+$/,
        ""
      )
    );

    setStatus("idle");
    setStatusMessage("");
    setError("");
    setProjectId(null);
    setModelUrl(null);
    setPreviewUrl(null);
    setProgress(0);
  };

  /* =======================================================
     CREATE PROJECT
     ======================================================= */

  const createProject = async () => {
    const response =
      await fetch(
        `${API_BASE}/projects`,
        {
          method: "POST",
          headers: {
            "Content-Type":
              "application/json",
          },
          body: JSON.stringify({
            name:
              projectName ||
              "Omni3D Reconstruction",
          }),
        }
      );

    if (!response.ok) {
      const text =
        await response.text();

      throw new Error(
        `Project creation failed: ${text}`
      );
    }

    return response.json();
  };

  /* =======================================================
     UPLOAD
     ======================================================= */

  const uploadFile = async (id) => {
    const formData =
      new FormData();

    formData.append(
      "file",
      selectedFile
    );

    const response =
      await fetch(
        `${API_BASE}/projects/${id}/upload`,
        {
          method: "POST",
          body: formData,
        }
      );

    if (!response.ok) {
      const text =
        await response.text();

      throw new Error(
        `Image upload failed: ${text}`
      );
    }

    return response.json();
  };

  /* =======================================================
     RECONSTRUCTION
     ======================================================= */

  const reconstruct = async (id) => {
    const response =
      await fetch(
        `${API_BASE}/projects/${id}/reconstruct`,
        {
          method: "POST",
          headers: {
            "Content-Type":
              "application/json",
          },
          body: JSON.stringify({
            mode: "cloud",
            quality: "high",
            generate_texture: true,
          }),
        }
      );

    if (!response.ok) {
      const text =
        await response.text();

      throw new Error(
        `Tripo reconstruction failed: ${text}`
      );
    }

    return response.json();
  };

  /* =======================================================
     MAIN FLOW
     ======================================================= */

  const handleUploadAndContinue =
    async () => {
      if (!selectedFile) {
        setError(
          "Please select an image first."
        );

        return;
      }

      try {
        setError("");
        setModelUrl(null);
        setPreviewUrl(null);

        /* CREATE */

        setStatus("creating");

        setStatusMessage(
          "Creating Omni3D project..."
        );

        setProgress(10);

        const project =
          await createProject();

        console.log(
          "OMNI3D PROJECT:",
          project
        );

        setProjectId(
          project.id
        );

        /* UPLOAD */

        setStatus("uploading");

        setStatusMessage(
          "Uploading image..."
        );

        setProgress(25);

        const uploadResult =
          await uploadFile(
            project.id
          );

        console.log(
          "OMNI3D UPLOAD RESULT:",
          uploadResult
        );

        setStatus("uploaded");

        setStatusMessage(
          "Image uploaded successfully."
        );

        setProgress(35);

        /* TRIPO */

        setStatus(
          "reconstructing"
        );

        setStatusMessage(
          "Tripo H3.1 is generating your 3D model..."
        );

        setProgress(45);

        const reconstruction =
          await reconstruct(
            project.id
          );

        console.log(
          "TRIPO RESULT:",
          reconstruction
        );

        /* =================================================
           RESULT URLS
           ================================================= */

        const generatedModelUrl =
          `${API_BASE}/projects/${project.id}/model`;

        const generatedPreviewUrl =
          `${API_BASE}/projects/${project.id}/preview`;

        console.log(
          "MODEL URL:",
          generatedModelUrl
        );

        console.log(
          "PREVIEW URL:",
          generatedPreviewUrl
        );

        /* =================================================
           VERIFY BACKEND FILES BEFORE VIEWER
           ================================================= */

        setStatusMessage(
          "Verifying generated 3D files..."
        );

        setProgress(80);

        const modelCheck =
          await fetch(
            generatedModelUrl,
            {
              method: "HEAD",
            }
          );

        console.log(
          "MODEL HEAD STATUS:",
          modelCheck.status
        );

        if (!modelCheck.ok) {
          throw new Error(
            `Generated GLB could not be accessed. Backend returned ${modelCheck.status}.`
          );
        }

        const previewCheck =
          await fetch(
            generatedPreviewUrl,
            {
              method: "HEAD",
            }
          );

        console.log(
          "PREVIEW HEAD STATUS:",
          previewCheck.status
        );

        /*
         * Cache-busting prevents the browser from
         * reusing a failed previous request.
         */

        const cacheBust =
          `?t=${Date.now()}`;

        setModelUrl(
          generatedModelUrl +
            cacheBust
        );

        setPreviewUrl(
          generatedPreviewUrl +
            cacheBust
        );

        setProgress(100);

        setStatus(
          "completed"
        );

        setStatusMessage(
          "3D reconstruction completed successfully."
        );

      } catch (err) {
        console.error(
          "OMNI3D ERROR:",
          err
        );

        setStatus("error");

        setProgress(0);

        setError(
          err?.message ||
            "Something went wrong during reconstruction."
        );
      }
    };

  /* =======================================================
     RESET
     ======================================================= */

  const reset = () => {
    setSelectedFile(null);
    setProjectId(null);
    setProjectName("");
    setStatus("idle");
    setStatusMessage("");
    setModelUrl(null);
    setPreviewUrl(null);
    setError("");
    setProgress(0);
  };

  /* =======================================================
     UI
     ======================================================= */

  return (
    <div className="app">

      {/* HEADER */}

      <header className="header">

        <div>
          <div className="brand">
            Omni3D
          </div>

          <div className="subtitle">
            AI Image → Functional 3D
          </div>
        </div>

        <div className="model-badge">
          <span className="status-dot" />
          Tripo H3.1
        </div>

      </header>

      <main className="main">

        {/* =================================================
            UPLOAD CARD
            ================================================= */}

        {!modelUrl && (
          <section className="card">

            <div className="card-header">

              <div>
                <h1>
                  New Reconstruction
                </h1>

                <p>
                  Upload an object image to
                  generate a functional 3D model.
                </p>
              </div>

              <div className="provider">
                <span className="status-dot" />
                Tripo H3.1
              </div>

            </div>

            {/* DROPZONE */}

            <label className="dropzone">

              <input
                type="file"
                accept=".jpg,.jpeg,.png,.webp"
                onChange={
                  handleFileChange
                }
                hidden
              />

              {!selectedFile ? (
                <div className="empty-upload">

                  <div className="upload-icon">
                    ↑
                  </div>

                  <h2>
                    Upload an image
                  </h2>

                  <p>
                    JPG, PNG or WebP
                  </p>

                  <span>
                    Click to browse
                  </span>

                </div>
              ) : (
                <div className="selected-upload">

                  <div className="success-icon">
                    ✓
                  </div>

                  <h2>
                    {selectedFile.name}
                  </h2>

                  <p>
                    {(
                      selectedFile.size /
                      1024
                    ).toFixed(1)}{" "}
                    KB
                  </p>

                  <span>
                    Click to choose another image
                  </span>

                </div>
              )}

            </label>

            {/* BUTTON */}

            <button
              className="primary-button"
              onClick={
                handleUploadAndContinue
              }
              disabled={
                !selectedFile ||
                status === "creating" ||
                status === "uploading" ||
                status === "reconstructing"
              }
            >

              {status === "creating"
                ? "Creating Project..."
                : status === "uploading"
                ? "Uploading..."
                : status === "reconstructing"
                ? "Generating 3D Model..."
                : "Upload & Continue →"}

            </button>

            {/* PROGRESS */}

            {status !== "idle" && (
              <div className="progress-area">

                <div className="progress-header">

                  <span>
                    {statusMessage}
                  </span>

                  <span>
                    {progress}%
                  </span>

                </div>

                <div className="progress-track">

                  <div
                    className="progress-bar"
                    style={{
                      width:
                        `${progress}%`,
                    }}
                  />

                </div>

              </div>
            )}

            {/* ERROR */}

            {error && (
              <div className="error-box">
                {error}
              </div>
            )}

            {/* PROJECT INFO */}

            {projectId && (
              <div className="project-info">

                <div>
                  <span>
                    PROJECT
                  </span>

                  <strong>
                    {projectName}
                  </strong>
                </div>

                <div>
                  <span>
                    STATUS
                  </span>

                  <strong>
                    {status}
                  </strong>
                </div>

              </div>
            )}

          </section>
        )}

        {/* =================================================
            PROCESSING
            ================================================= */}

        {status ===
          "reconstructing" && (
          <section className="processing-card">

            <div className="processing-spinner" />

            <h2>
              Creating your 3D model
            </h2>

            <p>
              Tripo H3.1 is processing the
              image. This may take a little while.
            </p>

          </section>
        )}

        {/* =================================================
            RESULT
            ================================================= */}

        {modelUrl &&
          status === "completed" && (
          <section className="viewer-card">

            <div className="viewer-header">

              <div>
                <h1>
                  3D Reconstruction
                </h1>

                <p>
                  Generated by Tripo H3.1
                </p>
              </div>

              <div className="completed-badge">
                <span>✓</span>
                Completed
              </div>

            </div>

            {/* PREVIEW */}

            {previewUrl && (
              <div
                style={{
                  marginBottom:
                    "20px",
                }}
              >
                <h3
                  style={{
                    marginBottom:
                      "10px",
                  }}
                >
                  Generated Preview
                </h3>

                <img
                  src={previewUrl}
                  alt="Tripo generated preview"
                  style={{
                    width: "100%",
                    maxHeight: "350px",
                    objectFit: "contain",
                    borderRadius: "14px",
                    background:
                      "#090b10",
                    display: "block",
                  }}
                  onLoad={() => {
                    console.log(
                      "OMNI3D: Preview loaded successfully"
                    );
                  }}
                  onError={(event) => {
                    console.error(
                      "OMNI3D: Preview failed to load"
                    );

                    event.currentTarget.style.display =
                      "none";
                  }}
                />
              </div>
            )}

            {/* 3D VIEWER */}

            <Viewer
              modelUrl={modelUrl}
            />

            {/* INFORMATION */}

            <div className="model-info">

              <div>
                <span>
                  ENGINE
                </span>

                <strong>
                  Tripo H3.1
                </strong>
              </div>

              <div>
                <span>
                  FORMAT
                </span>

                <strong>
                  GLB
                </strong>
              </div>

              <div>
                <span>
                  TEXTURE
                </span>

                <strong>
                  PBR
                </strong>
              </div>

            </div>

            {/* ACTIONS */}

            <div className="viewer-actions">

              <a
                href={modelUrl}
                download="omni3d_model.glb"
                className="secondary-button"
              >
                Download GLB
              </a>

              {previewUrl && (
                <a
                  href={previewUrl}
                  target="_blank"
                  rel="noreferrer"
                  className="secondary-button"
                >
                  Open Preview
                </a>
              )}

              <button
                className="secondary-button"
                onClick={reset}
              >
                New Reconstruction
              </button>

            </div>

          </section>
        )}

        {/* =================================================
            PIPELINE
            ================================================= */}

        <section className="pipeline">

          <div className="pipeline-title">
            RECONSTRUCTION PIPELINE
          </div>

          <div className="pipeline-steps">

            <div
              className={`pipeline-step ${
                selectedFile
                  ? "active"
                  : ""
              }`}
            >

              <div className="step-number">
                1
              </div>

              <div>
                <strong>
                  Upload
                </strong>

                <span>
                  Input image
                </span>
              </div>

            </div>

            <div className="pipeline-line" />

            <div
              className={`pipeline-step ${
                status ===
                  "reconstructing" ||
                status ===
                  "completed"
                  ? "active"
                  : ""
              }`}
            >

              <div className="step-number">
                2
              </div>

              <div>
                <strong>
                  AI Reconstruction
                </strong>

                <span>
                  Tripo H3.1
                </span>
              </div>

            </div>

            <div className="pipeline-line" />

            <div
              className={`pipeline-step ${
                status ===
                "completed"
                  ? "active"
                  : ""
              }`}
            >

              <div className="step-number">
                3
              </div>

              <div>
                <strong>
                  3D Viewer
                </strong>

                <span>
                  Interactive model
                </span>
              </div>

            </div>

          </div>

        </section>

      </main>

    </div>
  );
}

export default App;