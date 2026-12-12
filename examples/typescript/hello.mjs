// npm i && OPENAI_API_KEY=... node hello.mjs
import OpenAI from "openai";

const client = new OpenAI();
const resp = await client.responses.create({
  model: "gpt-6.3-astra",
  reasoning: { effort: "medium" },
  input: [
    { role: "developer", content: "You are a disciplined trading research assistant. Never invent prices." },
    { role: "user", content: "Explain the difference between a stop-market and a stop-limit order, with a gap-down example." },
  ],
});
console.log(resp.output_text);
