
"use client";

import { useEffect, useRef, useState } from "react";
import { API_URL } from "../../lib/api";

type EmotionResult = {
  success: boolean;
  emotion?: string;
  scores?: Record<string, number>;
  message: string;
};

export default function EmotionPage() {
  const videoRef = useRef<HTMLVideoElement>(null);
  const streamRef = useRef<MediaStream | null>(null);

  const [cameraOn, setCameraOn] = useState(false);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<EmotionResult | null>(null);
  const [error, setError] = useState("");
  const [cameraError, setCameraError] = useState("");

  // Stop webcam when leaving the page
  useEffect(() => {
    return () => {
      streamRef.current?.getTracks().forEach((track) => track.stop());
    };
  }, []);

  // Start webcam
  const startCamera = async () => {
    try {
      setCameraError("");
      setError("");
      setResult(null);

      const stream = await navigator.mediaDevices.getUserMedia({
        video: {
          facingMode: "user",
          width: { ideal: 640 },
          height: { ideal: 480 },
        },
        audio: false,
      });

      streamRef.current = stream;

      if (videoRef.current) {
        videoRef.current.srcObject = stream;
        await videoRef.current.play();
      }

      setCameraOn(true);
    } catch (err) {
      setCameraError(
        err instanceof Error
          ? err.message
          : "Unable to access your camera."
      );
    }
  };

  // Stop webcam
  const stopCamera = () => {
    streamRef.current?.getTracks().forEach((track) => track.stop());
    streamRef.current = null;

    if (videoRef.current) {
      videoRef.current.srcObject = null;
    }

    setCameraOn(false);
    setResult(null);
  };

  // Capture and analyze face
  const captureAndAnalyze = async () => {
    const video = videoRef.current;

    if (!video || !video.videoWidth) {
      setError("Camera is not ready. Please try again.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const canvas = document.createElement("canvas");

      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;

      const context = canvas.getContext("2d");

      if (!context) {
        throw new Error("Unable to capture image.");
      }

      context.drawImage(video, 0, 0, canvas.width, canvas.height);

      const blob = await new Promise<Blob>((resolve, reject) => {
        canvas.toBlob(
          (imageBlob) => {
            if (imageBlob) {
              resolve(imageBlob);
            } else {
              reject(new Error("Image capture failed."));
            }
          },
          "image/jpeg",
          0.9
        );
      });

      const formData = new FormData();

      formData.append("image", blob, "captured-face.jpg");

      const response = await fetch(
        `${API_URL}/api/emotion/analyze-face`,
        {
          method: "POST",
          body: formData,
        }
      );

      const data: EmotionResult = await response.json();

      if (!response.ok || !data.success) {
        throw new Error(data.message || "Emotion analysis failed.");
      }

      setResult(data);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong."
      );
    } finally {
      setLoading(false);
    }
  };

  const formatEmotion = (emotion: string) =>
    emotion.charAt(0).toUpperCase() + emotion.slice(1);

  const emotionEmoji: Record<string, string> = {
    happy: "😊",
    sad: "😔",
    angry: "😠",
    fear: "😨",
    surprise: "😲",
    disgust: "😖",
    neutral: "😐",
  };

  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-emerald-50 px-4 py-8">
      <div className="mx-auto max-w-5xl">

        {/* Header */}
        <div className="mb-8">
          <a
            href="/"
            className="mb-4 inline-block text-sm font-medium text-emerald-700 hover:text-emerald-900"
          >
            ← Back to Home
          </a>

          <div className="rounded-3xl bg-white p-8 shadow-xl ring-1 ring-emerald-100">

            <div className="flex flex-col gap-5 sm:flex-row sm:items-center sm:justify-between">

              <div className="flex items-center gap-4">
                <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-emerald-100 text-3xl">
                  🧠
                </div>

                <div>
                  <h1 className="text-3xl font-bold text-slate-800">
                    Emotion-Aware Assistance
                  </h1>

                  <p className="mt-1 text-slate-500">
                    Facial expression analysis powered by DeepFace AI
                  </p>
                </div>
              </div>

              <div className="rounded-2xl bg-emerald-50 px-5 py-4 text-center">
                <p className="text-xs font-semibold uppercase tracking-wide text-emerald-600">
                  AI Status
                </p>

                <p className="mt-1 font-bold text-emerald-700">
                  ● Available
                </p>
              </div>

            </div>
          </div>
        </div>

        {/* Camera Section */}
        <section className="mb-8 rounded-3xl bg-white p-6 shadow-xl ring-1 ring-slate-100">

          <div className="mb-5">
            <h2 className="text-xl font-bold text-slate-800">
              📷 Facial Expression Detection
            </h2>

            <p className="mt-2 text-sm text-slate-500">
              Start your camera, position your face clearly and capture
              an image to analyze facial expressions.
            </p>
          </div>

          {/* Camera Preview */}
          <div className="relative mx-auto flex aspect-video w-full max-w-2xl items-center justify-center overflow-hidden rounded-3xl bg-slate-900">

            <video
              ref={videoRef}
              autoPlay
              muted
              playsInline
              className={`h-full w-full object-cover ${
                cameraOn ? "" : "hidden"
              }`}
              style={{ transform: "scaleX(-1)" }}
            />

            {!cameraOn && (
              <div className="text-center text-white">
                <div className="mb-3 text-6xl">📷</div>

                <p className="font-semibold">
                  Camera Preview
                </p>

                <p className="mt-1 text-sm text-slate-400">
                  Click Start Camera to begin
                </p>
              </div>
            )}

            {cameraOn && (
              <div className="absolute left-4 top-4 rounded-full bg-red-500 px-3 py-1 text-xs font-semibold text-white">
                ● LIVE
              </div>
            )}

          </div>

          {/* Camera Error */}
          {cameraError && (
            <div className="mt-4 rounded-2xl border border-red-200 bg-red-50 p-4 text-sm text-red-700">
              ⚠️ {cameraError}
            </div>
          )}

          {/* Camera Controls */}
          <div className="mt-6 flex flex-wrap justify-center gap-3">

            {!cameraOn ? (
              <button
                onClick={startCamera}
                className="rounded-2xl bg-emerald-600 px-7 py-3 font-semibold text-white shadow-md transition hover:bg-emerald-700"
              >
                📷 Start Camera
              </button>
            ) : (
              <>
                <button
                  onClick={captureAndAnalyze}
                  disabled={loading}
                  className="rounded-2xl bg-blue-600 px-7 py-3 font-semibold text-white shadow-md transition hover:bg-blue-700 disabled:opacity-50"
                >
                  {loading ? "Analyzing..." : "📸 Capture & Analyze"}
                </button>

                <button
                  onClick={stopCamera}
                  disabled={loading}
                  className="rounded-2xl border border-red-200 bg-red-50 px-7 py-3 font-semibold text-red-600 transition hover:bg-red-100 disabled:opacity-50"
                >
                  Stop Camera
                </button>
              </>
            )}

          </div>

          {error && (
            <div className="mt-5 rounded-2xl border border-red-200 bg-red-50 p-4 text-sm font-medium text-red-700">
              ⚠️ {error}
            </div>
          )}

        </section>

        {/* Loading */}
        {loading && (
          <div className="mb-8 rounded-3xl bg-white p-8 text-center shadow-xl">

            <div className="mx-auto mb-4 h-10 w-10 animate-spin rounded-full border-4 border-emerald-100 border-t-emerald-600" />

            <h2 className="font-bold text-slate-800">
              Analyzing Facial Expression...
            </h2>

            <p className="mt-2 text-sm text-slate-500">
              DeepFace AI is processing your captured image.
            </p>

          </div>
        )}

        {/* Emotion Results */}
        {result?.success && result.scores && (
          <section className="space-y-6">

            <div className="rounded-3xl bg-white p-8 shadow-xl ring-1 ring-emerald-100">

              <div className="mb-6">
                <h2 className="text-2xl font-bold text-slate-800">
                  Emotion Analysis Results
                </h2>

                <p className="mt-1 text-sm text-slate-500">
                  Detected facial expression from your captured image.
                </p>
              </div>

              <div className="rounded-3xl bg-emerald-50 p-8 text-center">

                <div className="text-6xl">
                  {emotionEmoji[result.emotion || "neutral"] || "🙂"}
                </div>

                <p className="mt-4 text-sm font-semibold uppercase tracking-wide text-emerald-700">
                  Dominant Expression
                </p>

                <h3 className="mt-2 text-4xl font-bold text-slate-800">
                  {formatEmotion(result.emotion || "neutral")}
                </h3>

                <p className="mt-3 text-sm text-slate-600">
                  {result.message}
                </p>

              </div>

              {/* All Emotion Scores */}
              <div className="mt-8">

                <h3 className="mb-5 text-lg font-bold text-slate-800">
                  Emotion Confidence Scores
                </h3>

                <div className="space-y-5">

                  {Object.entries(result.scores)
                    .sort((a, b) => b[1] - a[1])
                    .map(([emotion, score]) => (

                      <div key={emotion}>

                        <div className="mb-2 flex items-center justify-between">
                          <span className="font-medium capitalize text-slate-700">
                            {emotionEmoji[emotion] || "🙂"}{" "}
                            {formatEmotion(emotion)}
                          </span>

                          <span className="font-bold text-emerald-700">
                            {score.toFixed(2)}%
                          </span>
                        </div>

                        <div className="h-3 overflow-hidden rounded-full bg-slate-100">
                          <div
                            className="h-full rounded-full bg-emerald-500 transition-all duration-700"
                            style={{
                              width: `${Math.min(100, Math.max(0, score))}%`,
                            }}
                          />
                        </div>

                      </div>
                    ))}

                </div>
              </div>

            </div>

            <div className="rounded-3xl border border-amber-200 bg-amber-50 p-5 text-sm leading-6 text-amber-800">
              <strong>Important:</strong> Facial expression detection is
              an experimental AI feature. Detected expressions do not
              reliably establish a person's actual emotions, mental health
              or psychological state. This feature is not a medical
              diagnosis. Images are processed by the configured backend.
            </div>

          </section>
        )}

      </div>
    </main>
  );
}
