// Support/resistance and trend from an OHLCV CSV.
// npm i && OPENAI_API_KEY=... node levels.mjs path/to/bars.csv
import { readFileSync } from "node:fs";
import OpenAI from "openai";

const csvText = readFileSync(process.argv[2] ?? "bars.csv", "utf8");
const client = new OpenAI();
const resp = await client.responses.create({
  model: "gpt-6.3-astra",
  reasoning: { effort: "high" },
  input: "Given this OHLCV CSV, list support/resistance levels and the current trend on daily and 4h:\n" + csvText,
});
console.log(resp.output_text);
