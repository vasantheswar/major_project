
import React, { useState } from 'react';

interface PredictorProps {
  onAnalyze: (text: string) => void;
  isLoading: boolean;
}

const Predictor: React.FC<PredictorProps> = ({ onAnalyze, isLoading }) => {
  const [text, setText] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (text.trim().length < 50) return;
    onAnalyze(text);
  };

  return (
    <div className="bg-white rounded-2xl shadow-sm border border-slate-200 p-6">
      <h2 className="text-lg font-semibold text-slate-900 mb-4">Input Text for Analysis</h2>
      <p className="text-sm text-slate-500 mb-6">
        Paste a representative sample of your writing (at least 50 words). This can be a blog post, a series of social media updates, or personal reflections. Our hybrid BERT+Bi-LSTM model will analyze linguistic patterns to predict your MBTI profile.
      </p>
      
      <form onSubmit={handleSubmit}>
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="I was thinking about how much I enjoy exploring new ideas, but at the same time, I find comfort in a well-structured plan..."
          className="w-full h-48 p-4 rounded-xl border border-slate-200 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 resize-none transition-all placeholder:text-slate-300"
        />
        <div className="mt-4 flex items-center justify-between">
          <span className="text-xs text-slate-400">
            {text.length} characters | Approx {text.split(/\s+/).filter(Boolean).length} words
          </span>
          <button
            type="submit"
            disabled={isLoading || text.trim().length < 50}
            className={`px-6 py-2 rounded-lg font-medium transition-all flex items-center gap-2 ${
              isLoading || text.trim().length < 50
                ? 'bg-slate-100 text-slate-400 cursor-not-allowed'
                : 'bg-indigo-600 text-white hover:bg-indigo-700 active:scale-95 shadow-lg shadow-indigo-100'
            }`}
          >
            {isLoading ? (
              <>
                <svg className="animate-spin h-4 w-4 text-white" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                Processing...
              </>
            ) : (
              'Run Prediction'
            )}
          </button>
        </div>
      </form>
    </div>
  );
};

export default Predictor;
