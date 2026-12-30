
"use client";

import { useEffect, useState } from "react";
import { API_URL } from "../../lib/api";

export default function ReportPage() {
  const [reportText, setReportText] = useState("");
  const [findings, setFindings] = useState<string[]>([]);

  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [selectedImage, setSelectedImage] = useState<File | null>(null);
  const [imagePreview, setImagePreview] = useState("");

  const [source, setSource] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  // Create and clean up image preview URL
  useEffect(() => {
    if (!selectedImage) {
      setImagePreview("");
      return;
    }

    const previewUrl = URL.createObjectURL(selectedImage);
    setImagePreview(previewUrl);

    return () => URL.revokeObjectURL(previewUrl);
  }, [selectedImage]);

  // Reset previous results
  const resetResults = () => {
    setFindings([]);
    setError("");
    setSuccess("");
    setSource("");
  };

  // Manual text analysis
  const analyzeReport = async () => {
    if (!reportText.trim()) {
      setError("Please enter your medical report text.");
      return;
    }

    setLoading(true);
    resetResults();

    try {
      const response = await fetch(
        `${API_URL}/api/report/analyze`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            report_text: reportText,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok || !data.success) {
        throw new Error(
          data.message || "Unable to analyze the report."
        );
      }

      setFindings(data.findings || []);
      setSource("Text Input");
      setSuccess("Medical report analyzed successfully!");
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

  // PDF selection
  const handleFileChange = (
    e: React.ChangeEvent<HTMLInputElement>
  ) => {
    const file = e.target.files?.[0];

    resetResults();

    if (!file) {
      setSelectedFile(null);
      return;
    }

    if (!file.name.toLowerCase().endsWith(".pdf")) {
      setError("Please select a PDF file.");
      setSelectedFile(null);
      e.target.value = "";
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      setError("PDF file must be smaller than 10 MB.");
      setSelectedFile(null);
      e.target.value = "";
      return;
    }

    setSelectedFile(file);
  };

  // PDF upload and analysis
  const uploadPDF = async () => {
    if (!selectedFile) {
      setError("Please select a medical PDF first.");
      return;
    }

    setLoading(true);
    resetResults();

    try {
      const formData = new FormData();
      formData.append("file", selectedFile);

      const response = await fetch(
        `${API_URL}/api/report/upload-pdf`,
        {
          method: "POST",
          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok || !data.success) {
        throw new Error(
          data.detail || data.message || "Unable to analyze PDF."
        );
      }

      setFindings(data.findings || []);
      setReportText(data.extracted_text || "");
      setSource("PDF Upload");

      setSuccess(
        `PDF analyzed successfully! ${data.total_pages} page(s) processed.`
      );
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

  // Image selection
  const handleImageChange = (
    e: React.ChangeEvent<HTMLInputElement>
  ) => {
    const file = e.target.files?.[0];

    resetResults();

    if (!file) {
      setSelectedImage(null);
      return;
    }

    const allowedTypes = [
      "image/jpeg",
      "image/png",
      "image/webp",
    ];

    if (!allowedTypes.includes(file.type)) {
      setError("Please select a JPG, JPEG, PNG or WEBP image.");
      setSelectedImage(null);
      e.target.value = "";
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      setError("Image must be smaller than 10 MB.");
      setSelectedImage(null);
      e.target.value = "";
      return;
    }

    setSelectedImage(file);
  };

  // Image upload and OCR analysis
  const uploadImage = async () => {
    if (!selectedImage) {
      setError("Please select a medical report image first.");
      return;
    }

    setLoading(true);
    resetResults();

    try {
      const formData = new FormData();
      formData.append("file", selectedImage);

      const response = await fetch(
        `${API_URL}/api/report/upload-image`,
        {
          method: "POST",
          body: formData,
        }
      );

      const data = await response.json();

      if (!response.ok || !data.success) {
        throw new Error(
          data.detail || data.message || "Unable to analyze image."
        );
      }

      setFindings(data.findings || []);
      setReportText(data.extracted_text || "");
      setSource("Image Upload");

      setSuccess(
        "Image processed successfully! Text extracted using OCR."
      );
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

  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-emerald-50 px-4 py-8">
      <div className="mx-auto max-w-6xl">

        {/* Header */}
        <div className="mb-8">
          <a
            href="/"
            className="mb-4 inline-block text-sm font-medium text-emerald-700 hover:text-emerald-900"
          >
            ← Back to Home
          </a>

          <div className="rounded-3xl bg-white/90 p-8 shadow-xl ring-1 ring-emerald-100 backdrop-blur">
            <div className="flex flex-col gap-5 md:flex-row md:items-center md:justify-between">

              <div className="flex items-center gap-4">
                <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-blue-100 text-3xl">
                  📄
                </div>

                <div>
                  <h1 className="text-3xl font-bold text-slate-800">
                    Medical Report Analyzer
                  </h1>

                  <p className="mt-1 text-slate-500">
                    Upload medical reports or enter text for AI analysis.
                  </p>
                </div>
              </div>

              <div className="rounded-2xl bg-emerald-50 px-5 py-4 text-center">
                <p className="text-xs font-semibold uppercase tracking-wide text-emerald-600">
                  Analyzer Status
                </p>

                <p className="mt-1 font-bold text-emerald-700">
                  ● Online
                </p>
              </div>

            </div>
          </div>
        </div>

        {/* PDF Upload */}
        <section className="mb-8 rounded-3xl bg-white p-6 shadow-xl ring-1 ring-emerald-100">

          <div className="mb-5 flex items-center gap-3">
            <span className="text-3xl">📑</span>

            <div>
              <h2 className="text-xl font-bold text-slate-800">
                Upload Medical Report – PDF
              </h2>

              <p className="text-sm text-slate-500">
                Upload your medical report in PDF format.
              </p>
            </div>
          </div>

          <label
            htmlFor="pdf-upload"
            className="flex cursor-pointer flex-col items-center justify-center rounded-2xl border-2 border-dashed border-emerald-200 bg-emerald-50/50 p-10 text-center transition hover:border-emerald-400 hover:bg-emerald-50"
          >
            <span className="mb-3 text-5xl">📄</span>

            <span className="font-semibold text-slate-700">
              Click to upload your PDF
            </span>

            <span className="mt-2 text-sm text-slate-500">
              PDF files only · Maximum size 10 MB
            </span>

            <input
              id="pdf-upload"
              type="file"
              accept=".pdf,application/pdf"
              onChange={handleFileChange}
              className="hidden"
            />
          </label>

          {selectedFile && (
            <div className="mt-4 flex flex-col justify-between gap-3 rounded-2xl border border-emerald-200 bg-emerald-50 p-4 sm:flex-row sm:items-center">

              <div className="flex items-center gap-3">
                <span className="text-2xl">📕</span>

                <div>
                  <p className="font-semibold text-slate-700">
                    {selectedFile.name}
                  </p>

                  <p className="text-xs text-slate-500">
                    {(selectedFile.size / (1024 * 1024)).toFixed(2)} MB
                  </p>
                </div>
              </div>

              <button
                onClick={() => setSelectedFile(null)}
                className="text-sm font-semibold text-red-600 hover:text-red-800"
              >
                Remove PDF ✕
              </button>

            </div>
          )}

          <button
            onClick={uploadPDF}
            disabled={loading || !selectedFile}
            className="mt-5 w-full rounded-2xl bg-emerald-600 px-7 py-3 font-semibold text-white shadow-md transition hover:bg-emerald-700 disabled:cursor-not-allowed disabled:opacity-50 sm:w-auto"
          >
            {loading ? "Processing PDF..." : "Upload & Analyze PDF →"}
          </button>

        </section>

        {/* Image Upload */}
        <section className="mb-8 rounded-3xl bg-white p-6 shadow-xl ring-1 ring-blue-100">

          <div className="mb-5 flex items-center gap-3">
            <span className="text-3xl">🖼️</span>

            <div>
              <h2 className="text-xl font-bold text-slate-800">
                Upload Medical Report – Image
              </h2>

              <p className="text-sm text-slate-500">
                Upload a scanned or photographed medical report.
              </p>
            </div>
          </div>

          <label
            htmlFor="image-upload"
            className="flex cursor-pointer flex-col items-center justify-center rounded-2xl border-2 border-dashed border-blue-200 bg-blue-50/50 p-10 text-center transition hover:border-blue-400 hover:bg-blue-50"
          >
            <span className="mb-3 text-5xl">📸</span>

            <span className="font-semibold text-slate-700">
              Click to upload your report image
            </span>

            <span className="mt-2 text-sm text-slate-500">
              JPG, JPEG, PNG or WEBP · Maximum size 10 MB
            </span>

            <input
              id="image-upload"
              type="file"
              accept="image/jpeg,image/png,image/webp"
              onChange={handleImageChange}
              className="hidden"
            />
          </label>

          {selectedImage && (
            <div className="mt-5 rounded-2xl border border-blue-200 bg-blue-50 p-4">

              <div className="mb-4 flex flex-col justify-between gap-3 sm:flex-row sm:items-center">

                <div>
                  <p className="font-semibold text-slate-700">
                    {selectedImage.name}
                  </p>

                  <p className="text-xs text-slate-500">
                    {(selectedImage.size / (1024 * 1024)).toFixed(2)} MB
                  </p>
                </div>

                <button
                  onClick={() => setSelectedImage(null)}
                  className="text-sm font-semibold text-red-600 hover:text-red-800"
                >
                  Remove Image ✕
                </button>

              </div>

              {imagePreview && (
                <div className="flex justify-center rounded-xl bg-white p-3">
                  <img
                    src={imagePreview}
                    alt="Medical report preview"
                    className="max-h-80 max-w-full rounded-lg object-contain"
                  />
                </div>
              )}

            </div>
          )}

          <button
            onClick={uploadImage}
            disabled={loading || !selectedImage}
            className="mt-5 w-full rounded-2xl bg-blue-600 px-7 py-3 font-semibold text-white shadow-md transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50 sm:w-auto"
          >
            {loading ? "Extracting & Analyzing..." : "Upload & Analyze Image →"}
          </button>

          <p className="mt-3 text-xs leading-5 text-slate-500">
            OCR extracts readable text from report images. It does not
            interpret X-rays, MRI scans or CT scan images.
          </p>

        </section>

        {/* Divider */}
        <div className="mb-8 flex items-center gap-4">
          <div className="h-px flex-1 bg-slate-200" />
          <span className="text-sm font-semibold text-slate-400">
            OR ENTER TEXT MANUALLY
          </span>
          <div className="h-px flex-1 bg-slate-200" />
        </div>

        {/* Text Input */}
        <section className="mb-8 rounded-3xl bg-white p-6 shadow-xl ring-1 ring-slate-100">

          <label
            htmlFor="report"
            className="mb-3 block text-lg font-bold text-slate-800"
          >
            Enter Medical Report
          </label>

          <textarea
            id="report"
            value={reportText}
            onChange={(e) => {
              setReportText(e.target.value);
              resetResults();
            }}
            placeholder="Example: Hemoglobin 11.2 g/dL, Glucose 105 mg/dL, Cholesterol 210 mg/dL..."
            rows={8}
            className="w-full resize-none rounded-2xl border border-slate-200 bg-slate-50 p-5 text-slate-800 outline-none transition focus:border-blue-400 focus:ring-4 focus:ring-blue-100"
          />

          <div className="mt-4 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">

            <p className="text-sm text-slate-500">
              Enter or paste your medical report details.
            </p>

            <button
              onClick={analyzeReport}
              disabled={loading}
              className="rounded-2xl bg-blue-600 px-7 py-3 font-semibold text-white shadow-md transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-60"
            >
              {loading ? "Analyzing..." : "Analyze Text →"}
            </button>

          </div>

        </section>

        {/* Messages */}
        {error && (
          <div className="mb-6 rounded-2xl border border-red-200 bg-red-50 p-4 text-sm font-medium text-red-700">
            ⚠️ {error}
          </div>
        )}

        {success && (
          <div className="mb-6 rounded-2xl border border-emerald-200 bg-emerald-50 p-4 text-sm font-medium text-emerald-700">
            ✓ {success}
          </div>
        )}

        {/* Loading */}
        {loading && (
          <div className="mb-8 rounded-3xl bg-white p-10 text-center shadow-xl">

            <div className="mx-auto mb-4 h-10 w-10 animate-spin rounded-full border-4 border-emerald-100 border-t-emerald-600" />

            <h2 className="font-bold text-slate-800">
              Analyzing Medical Report...
            </h2>

            <p className="mt-2 text-sm text-slate-500">
              MedAssist AI is extracting and identifying health parameters.
            </p>

          </div>
        )}

        {/* Results */}
        {findings.length > 0 && !loading && (
          <section className="space-y-6">

            <div className="rounded-3xl bg-white p-6 shadow-xl ring-1 ring-emerald-100">

              <div className="mb-5 flex items-center gap-3">
                <span className="text-3xl">🔬</span>

                <div>
                  <h2 className="text-2xl font-bold text-slate-800">
                    Analysis Results
                  </h2>

                  <p className="text-sm text-slate-500">
                    Source: {source} · Recognized parameters
                  </p>
                </div>
              </div>

              <div className="space-y-4">

                {findings.map((finding, index) => (
                  <div
                    key={index}
                    className="flex items-start gap-4 rounded-2xl border border-emerald-100 bg-emerald-50 p-5"
                  >
                    <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-emerald-600 font-bold text-white">
                      ✓
                    </div>

                    <div>
                      <p className="font-medium leading-6 text-slate-700">
                        {finding}
                      </p>
                    </div>
                  </div>
                ))}

              </div>

            </div>

            {/* Extracted PDF or Image Text */}
            {(source === "PDF Upload" || source === "Image Upload") && (
              <div className="rounded-3xl bg-white p-6 shadow-xl ring-1 ring-blue-100">

                <h2 className="mb-3 text-xl font-bold text-slate-800">
                  📃 Extracted {source === "PDF Upload" ? "PDF" : "Image"} Text
                </h2>

                <p className="mb-3 text-xs text-amber-700">
                  Please verify extracted values against the original report.
                  OCR may misread numbers or medical terms.
                </p>

                <textarea
                  value={reportText}
                  readOnly
                  rows={8}
                  className="w-full rounded-2xl border border-slate-200 bg-slate-50 p-4 text-sm leading-6 text-slate-700"
                />

              </div>
            )}

            {/* Summary */}
            <div className="grid gap-5 md:grid-cols-3">

              <div className="rounded-3xl bg-white p-6 shadow-lg ring-1 ring-slate-100">
                <p className="text-sm font-medium text-slate-500">
                  Parameters Detected
                </p>

                <p className="mt-2 text-3xl font-bold text-blue-600">
                  {findings.length}
                </p>
              </div>

              <div className="rounded-3xl bg-white p-6 shadow-lg ring-1 ring-slate-100">
                <p className="text-sm font-medium text-slate-500">
                  Analyzer
                </p>

                <p className="mt-2 text-xl font-bold text-emerald-600">
                  MedAssist AI
                </p>
              </div>

              <div className="rounded-3xl bg-white p-6 shadow-lg ring-1 ring-slate-100">
                <p className="text-sm font-medium text-slate-500">
                  Input Source
                </p>

                <p className="mt-2 text-xl font-bold text-emerald-600">
                  {source}
                </p>
              </div>

            </div>

            {/* Disclaimer */}
            <div className="rounded-3xl border border-amber-200 bg-amber-50 p-5 text-sm leading-6 text-amber-800">
              <strong>Important:</strong> This report analyzer identifies
              recognized health parameters from the provided report.
              It does not diagnose medical conditions or replace
              professional medical interpretation.
            </div>

          </section>
        )}

      </div>
    </main>
  );
}
