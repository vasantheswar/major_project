
import { GoogleGenAI, Type } from "@google/genai";
import { PredictionResult } from "../types";

export const predictPersonality = async (text: string): Promise<PredictionResult> => {
  const ai = new GoogleGenAI({ apiKey: process.env.API_KEY });
  
  const response = await ai.models.generateContent({
    model: 'gemini-3-pro-preview',
    contents: `Analyze the following text using the methodology described in the research paper "Personality Trait Prediction from Text Using Transformer Embeddings and Deep Sequence Modeling Techniques". 
    Focus on linguistic features like emotive vocabulary, abstraction levels, social references, and planning expressions.
    
    User Text:
    "${text}"
    
    Provide the MBTI personality type (one of the 16 standard types) and a breakdown of scores (0-100) for each dimension.`,
    config: {
      responseMimeType: "application/json",
      responseSchema: {
        type: Type.OBJECT,
        properties: {
          personalityType: { type: Type.STRING },
          scores: {
            type: Type.OBJECT,
            properties: {
              introversion: { type: Type.NUMBER },
              extraversion: { type: Type.NUMBER },
              sensing: { type: Type.NUMBER },
              intuition: { type: Type.NUMBER },
              thinking: { type: Type.NUMBER },
              feeling: { type: Type.NUMBER },
              judging: { type: Type.NUMBER },
              perceiving: { type: Type.NUMBER },
            },
            required: ["introversion", "extraversion", "sensing", "intuition", "thinking", "feeling", "judging", "perceiving"]
          },
          analysis: { type: Type.STRING },
          linguisticPatterns: {
            type: Type.ARRAY,
            items: { type: Type.STRING }
          }
        },
        required: ["personalityType", "scores", "analysis", "linguisticPatterns"]
      }
    }
  });

  const textResponse = response.text;
  if (!textResponse) throw new Error("Failed to get response from AI");
  
  return JSON.parse(textResponse) as PredictionResult;
};
