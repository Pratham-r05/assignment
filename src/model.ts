import "dotenv/config";
import { google } from "@ai-sdk/google";
import { createOpenAI, openai } from "@ai-sdk/openai";
import { anthropic } from "@ai-sdk/anthropic";
import type { LanguageModel } from "ai";

// MODEL looks like "google:gemini-3.5-flash-lite". Change it in .env.
export function getModel(): LanguageModel {
  const spec = process.env.MODEL ?? "google:gemini-3.5-flash-lite";
  const [provider, ...rest] = spec.split(":");
  const id = rest.join(":");
  if (!id) throw new Error(`MODEL should look like provider:model-id, got "${spec}"`);

  switch (provider) {
    case "google":
      return google(id);
    case "openai":
      return openai(id);
    case "anthropic":
      return anthropic(id);
    case "openrouter":
      return openrouter(id);
    default:
      throw new Error(`Unknown provider "${provider}". Use google, openai, anthropic, or openrouter.`);
  }
}

// OpenRouter speaks the OpenAI chat completions API.
function openrouter(id: string): LanguageModel {
  // The "" default matters: with undefined, the OpenAI client would send OPENAI_API_KEY to OpenRouter.
  const apiKey = process.env.OPENROUTER_API_KEY ?? "";
  return createOpenAI({ baseURL: "https://openrouter.ai/api/v1", apiKey }).chat(id);
}
