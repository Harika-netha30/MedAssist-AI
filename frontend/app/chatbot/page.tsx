"use client";

import { useEffect, useRef, useState } from "react";
import { API_URL } from "../../lib/api";

type Message = {
  role: "user" | "assistant";
  content: string;
};

type Language = {
  code: string;
  name: string;
  flag: string;
};

type SpeechRecognitionEvent = Event & {
  results: SpeechRecognitionResultList;
};

type SpeechRecognitionInstance = {
  continuous: boolean;
  interimResults: boolean;
  lang: string;
  start: () => void;
  stop: () => void;
  abort: () => void;
  onstart: (() => void) | null;
  onend: (() => void) | null;
  onerror: ((event: Event) => void) | null;
  onresult: ((event: SpeechRecognitionEvent) => void) | null;
};

type SpeechRecognitionConstructor = new () => SpeechRecognitionInstance;

declare global {
  interface Window {
    SpeechRecognition?: SpeechRecognitionConstructor;
    webkitSpeechRecognition?: SpeechRecognitionConstructor;
  }
}

export default function ChatbotPage() {
  const [input, setInput] = useState("");

  const [messages, setMessages] = useState<Message[]>([
    {
      role: "assistant",
      content:
        "Hello! 👋 I'm MedAssist AI. Tell me about your health concern, symptoms, or any general health question.",
    },
  ]);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  // Voice states
  const [isListening, setIsListening] = useState(false);
  const [isSpeaking, setIsSpeaking] = useState(false);
  const [voiceSupported, setVoiceSupported] = useState(true);

  // Language
  const languages: Language[] = [
    {
      code: "en-IN",
      name: "English",
      flag: "🇮🇳",
    },
    {
      code: "hi-IN",
      name: "Hindi",
      flag: "🇮🇳",
    },
    {
      code: "te-IN",
      name: "Telugu",
      flag: "🇮🇳",
    },
  ];

  const [selectedLanguage, setSelectedLanguage] = useState("en-IN");

  const recognitionRef = useRef<SpeechRecognitionInstance | null>(null);

  // Used to control the generated Edge TTS audio
  const audioRef = useRef<HTMLAudioElement | null>(null);

  // --------------------------------------------------
  // VOICE RECOGNITION SETUP
  // --------------------------------------------------

  useEffect(() => {
    const SpeechRecognition =
      window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      setVoiceSupported(false);
      return;
    }

    const recognition = new SpeechRecognition();

    recognition.continuous = false;
    recognition.interimResults = true;
    recognition.lang = selectedLanguage;

    recognition.onstart = () => {
      setIsListening(true);
      setError("");
    };

    recognition.onresult = (event: SpeechRecognitionEvent) => {
      let transcript = "";

      for (let i = 0; i < event.results.length; i++) {
        transcript += event.results[i][0].transcript;
      }

      setInput(transcript);
    };

    recognition.onerror = () => {
      setIsListening(false);

      setError(
        "Microphone access failed. Please allow microphone permission and try again."
      );
    };

    recognition.onend = () => {
      setIsListening(false);
    };

    recognitionRef.current = recognition;

    return () => {
      recognition.abort();
    };
  }, [selectedLanguage]);

  // --------------------------------------------------
  // LANGUAGE CHANGE
  // --------------------------------------------------

  const changeLanguage = (languageCode: string) => {
    if (isListening && recognitionRef.current) {
      recognitionRef.current.stop();
      setIsListening(false);
    }

    stopSpeaking();

    setSelectedLanguage(languageCode);
    setError("");
  };

  // --------------------------------------------------
  // START / STOP LISTENING
  // --------------------------------------------------

  const toggleVoice = () => {
    if (!voiceSupported) {
      setError(
        "Voice input is not supported in this browser. Please use Google Chrome or Microsoft Edge."
      );
      return;
    }

    if (!recognitionRef.current) return;

    if (isListening) {
      recognitionRef.current.stop();
      setIsListening(false);
      return;
    }

    setError("");

    try {
      recognitionRef.current.lang = selectedLanguage;
      recognitionRef.current.start();
    } catch {
      setIsListening(false);
    }
  };

  // --------------------------------------------------
  // TEXT TO SPEECH - EDGE NEURAL TTS
  // --------------------------------------------------

  const speakResponse = async (text: string) => {
    if (!text.trim()) return;

    try {
      // Stop any currently playing audio
      if (audioRef.current) {
        audioRef.current.pause();
        audioRef.current.currentTime = 0;
        audioRef.current = null;
      }

      setIsSpeaking(true);
      setError("");

      console.log("Generating Edge TTS...");
      console.log("Language:", selectedLanguage);

      const response = await fetch(
        `${API_URL}/api/tts/speak`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            text: text,
            language: selectedLanguage,
          }),
        }
      );

      if (!response.ok) {
        let errorMessage = "Unable to generate speech.";

        try {
          const errorData = await response.json();

          if (errorData?.detail) {
            errorMessage = errorData.detail;
          }
        } catch {
          // Ignore JSON parsing error
        }

        throw new Error(errorMessage);
      }

      // Convert backend MP3 response into browser audio
      const audioBlob = await response.blob();

      const audioUrl = URL.createObjectURL(audioBlob);

      const audio = new Audio(audioUrl);

      audioRef.current = audio;

      audio.onended = () => {
        setIsSpeaking(false);

        URL.revokeObjectURL(audioUrl);

        if (audioRef.current === audio) {
          audioRef.current = null;
        }
      };

      audio.onerror = () => {
        setIsSpeaking(false);

        URL.revokeObjectURL(audioUrl);

        if (audioRef.current === audio) {
          audioRef.current = null;
        }

        setError("Unable to play the AI voice.");
      };

      await audio.play();

      console.log("MedAssist AI voice started.");

    } catch (err) {
      console.error("Edge TTS error:", err);

      setIsSpeaking(false);

      setError(
        err instanceof Error
          ? err.message
          : "Unable to generate AI voice."
      );
    }
  };

  // --------------------------------------------------
  // STOP AI SPEECH
  // --------------------------------------------------

  const stopSpeaking = () => {
    if (audioRef.current) {
      audioRef.current.pause();
      audioRef.current.currentTime = 0;

      audioRef.current = null;
    }

    setIsSpeaking(false);
  };

  // --------------------------------------------------
  // SEND MESSAGE
  // --------------------------------------------------

  const sendMessage = async () => {
    if (!input.trim() || loading) return;

    // Stop listening if microphone is active
    if (isListening && recognitionRef.current) {
      recognitionRef.current.stop();
      setIsListening(false);
    }

    // Stop previous speech
    stopSpeaking();

    const userMessage = input.trim();

    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        content: userMessage,
      },
    ]);

    setInput("");
    setError("");
    setLoading(true);

    try {
      const response = await fetch(
        `${API_URL}/api/chatbot/ask`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            message: userMessage,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok || !data.success) {
        throw new Error(
          data.message || "Unable to get a response."
        );
      }

      const aiResponse = data.response;

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: aiResponse,
        },
      ]);

      // Speak AI response using Edge Neural TTS
      await speakResponse(aiResponse);

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Something went wrong. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  // --------------------------------------------------
  // ENTER KEY
  // --------------------------------------------------

  const handleKeyDown = (
    e: React.KeyboardEvent<HTMLTextAreaElement>
  ) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  const currentLanguage =
    languages.find(
      (lang) => lang.code === selectedLanguage
    ) || languages[0];

  return (
    <main className="min-h-screen bg-gradient-to-br from-emerald-50 via-white to-teal-50 px-4 py-8">
      <div className="mx-auto flex min-h-[90vh] max-w-5xl flex-col">

        {/* Header */}
        <div className="mb-5">
          <a
            href="/"
            className="mb-4 inline-block text-sm font-medium text-emerald-700 hover:text-emerald-900"
          >
            ← Back to Home
          </a>

          <div className="rounded-3xl bg-white/90 p-6 shadow-xl ring-1 ring-emerald-100 backdrop-blur">
            <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">

              <div className="flex items-center gap-4">
                <div className="flex h-14 w-14 items-center justify-center rounded-2xl bg-emerald-100 text-3xl">
                  🤖
                </div>

                <div>
                  <h1 className="text-2xl font-bold text-slate-800">
                    MedAssist AI
                  </h1>

                  <p className="text-sm text-slate-500">
                    AI Healthcare Assistant
                  </p>
                </div>
              </div>

              <div className="flex items-center gap-3">

                {/* Language Selector */}
                <div className="rounded-2xl bg-slate-50 px-3 py-2 ring-1 ring-slate-200">
                  <label className="block text-[10px] font-semibold uppercase tracking-wide text-slate-400">
                    Voice Language
                  </label>

                  <select
                    value={selectedLanguage}
                    onChange={(e) =>
                      changeLanguage(e.target.value)
                    }
                    className="mt-1 bg-transparent text-sm font-semibold text-slate-700 outline-none"
                  >
                    {languages.map((language) => (
                      <option
                        key={language.code}
                        value={language.code}
                      >
                        {language.flag} {language.name}
                      </option>
                    ))}
                  </select>
                </div>

                {/* AI Status */}
                <div className="rounded-2xl bg-emerald-50 px-5 py-3 text-center">
                  <p className="text-xs font-semibold uppercase tracking-wide text-emerald-600">
                    AI Status
                  </p>

                  <p className="mt-1 font-bold text-emerald-700">
                    ● Online
                  </p>
                </div>

              </div>
            </div>
          </div>
        </div>

        {/* Selected Language Indicator */}
        <div className="mb-4 flex items-center justify-center">
          <div className="rounded-full bg-white px-4 py-2 text-xs font-medium text-slate-500 shadow-sm ring-1 ring-slate-100">
            🎤 Voice language:{" "}
            <span className="font-bold text-emerald-700">
              {currentLanguage.flag} {currentLanguage.name}
            </span>
          </div>
        </div>

        {/* Chat Area */}
        <div className="flex flex-1 flex-col overflow-hidden rounded-3xl bg-white shadow-xl ring-1 ring-slate-100">

          {/* Messages */}
          <div className="flex-1 space-y-5 overflow-y-auto p-5 sm:p-7">

            {messages.map((message, index) => (
              <div
                key={index}
                className={`flex ${
                  message.role === "user"
                    ? "justify-end"
                    : "justify-start"
                }`}
              >
                <div
                  className={`max-w-[85%] rounded-3xl px-5 py-4 shadow-sm ${
                    message.role === "user"
                      ? "rounded-br-md bg-emerald-600 text-white"
                      : "rounded-bl-md bg-slate-100 text-slate-700"
                  }`}
                >
                  <p className="mb-1 text-xs font-semibold opacity-70">
                    {message.role === "user"
                      ? "You"
                      : "MedAssist AI"}
                  </p>

                  <p className="whitespace-pre-wrap text-sm leading-7">
                    {message.content}
                  </p>

                  {/* Speak individual AI response */}
                  {message.role === "assistant" && (
                    <button
                      onClick={() =>
                        speakResponse(message.content)
                      }
                      className="mt-3 rounded-xl bg-white/70 px-3 py-1.5 text-xs font-medium text-emerald-700 transition hover:bg-white"
                    >
                      🔊 Listen
                    </button>
                  )}
                </div>
              </div>
            ))}

            {/* Loading */}
            {loading && (
              <div className="flex justify-start">
                <div className="rounded-3xl rounded-bl-md bg-slate-100 px-5 py-4 text-slate-500">
                  <div className="flex items-center gap-2">

                    <span className="h-2 w-2 animate-bounce rounded-full bg-emerald-500" />

                    <span
                      className="h-2 w-2 animate-bounce rounded-full bg-emerald-500"
                      style={{
                        animationDelay: "0.15s",
                      }}
                    />

                    <span
                      className="h-2 w-2 animate-bounce rounded-full bg-emerald-500"
                      style={{
                        animationDelay: "0.3s",
                      }}
                    />

                    <span className="ml-2 text-sm">
                      MedAssist AI is thinking...
                    </span>

                  </div>
                </div>
              </div>
            )}

          </div>

          {/* Error */}
          {error && (
            <div className="mx-5 mb-3 rounded-2xl border border-red-200 bg-red-50 p-3 text-sm text-red-700">
              ⚠️ {error}
            </div>
          )}

          {/* Voice Speaking Status */}
          {isSpeaking && (
            <div className="mx-5 mb-3 flex items-center justify-between rounded-2xl border border-teal-200 bg-teal-50 px-4 py-3">

              <div className="flex items-center gap-2 text-sm font-medium text-teal-700">
                <span className="animate-pulse text-lg">
                  🔊
                </span>

                MedAssist AI is speaking in{" "}
                {currentLanguage.name}...
              </div>

              <button
                onClick={stopSpeaking}
                className="rounded-xl bg-teal-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-teal-700"
              >
                Stop
              </button>

            </div>
          )}

          {/* Input Area */}
          <div className="border-t border-slate-100 bg-slate-50 p-4 sm:p-5">

            <div className="flex gap-3">

              {/* Text Input */}
              <textarea
                value={input}
                onChange={(e) =>
                  setInput(e.target.value)
                }
                onKeyDown={handleKeyDown}
                placeholder={
                  isListening
                    ? `🎙️ Listening in ${currentLanguage.name}...`
                    : "Ask MedAssist AI something..."
                }
                rows={2}
                className={`flex-1 resize-none rounded-2xl border bg-white p-4 text-sm text-slate-800 outline-none transition focus:ring-4 ${
                  isListening
                    ? "border-red-400 focus:border-red-400 focus:ring-red-100"
                    : "border-slate-200 focus:border-emerald-400 focus:ring-emerald-100"
                }`}
              />

              {/* Voice Button */}
              <button
                onClick={toggleVoice}
                disabled={loading}
                title={
                  isListening
                    ? "Stop listening"
                    : `Speak in ${currentLanguage.name}`
                }
                className={`flex min-w-[78px] flex-col items-center justify-center rounded-2xl px-4 font-semibold text-white shadow-md transition ${
                  isListening
                    ? "animate-pulse bg-red-500 hover:bg-red-600"
                    : "bg-teal-600 hover:bg-teal-700"
                } disabled:cursor-not-allowed disabled:opacity-50`}
              >
                <span className="text-2xl">
                  {isListening ? "⏹️" : "🎤"}
                </span>

                <span className="mt-1 text-xs">
                  {isListening ? "Stop" : "Voice"}
                </span>
              </button>

              {/* Send */}
              <button
                onClick={sendMessage}
                disabled={
                  loading || !input.trim()
                }
                className="self-stretch rounded-2xl bg-emerald-600 px-5 font-semibold text-white shadow-md transition hover:bg-emerald-700 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {loading ? "..." : "Send →"}
              </button>

            </div>

            {/* Input Hint */}
            <div className="mt-2 flex flex-wrap items-center justify-between gap-2 text-xs text-slate-400">

              <p>
                Press Enter to send • Shift + Enter for a new line
              </p>

              {isListening && (
                <p className="font-semibold text-red-500">
                  🎙️ Listening in{" "}
                  {currentLanguage.name}...
                </p>
              )}

            </div>

          </div>
        </div>

        {/* Disclaimer */}
        <div className="mt-4 rounded-2xl border border-amber-200 bg-amber-50 p-4 text-center text-xs leading-5 text-amber-800">
          <strong>Important:</strong> MedAssist AI provides general
          health information and preliminary assistance. It does not
          replace professional medical diagnosis or treatment.
        </div>

      </div>
    </main>
  );
}