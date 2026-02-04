
export enum MBTIDimension {
  IE = 'Introversion/Extraversion',
  SN = 'Sensing/Intuition',
  TF = 'Thinking/Feeling',
  JP = 'Judging/Perceiving'
}

export interface PredictionResult {
  personalityType: string;
  scores: {
    introversion: number;
    extraversion: number;
    sensing: number;
    intuition: number;
    thinking: number;
    feeling: number;
    judging: number;
    perceiving: number;
  };
  analysis: string;
  linguisticPatterns: string[];
}

export interface ChartData {
  name: string;
  dim1: number;
  dim2: number;
  label1: string;
  label2: string;
}
