
import React, { useState } from 'react';
import Header from './components/Header';
import Predictor from './components/Predictor';
import Results from './components/Results';
import { PredictionResult } from './types';
import { predictPersonality } from './services/geminiService';

const App: React.FC = () => {
  const [result, setResult] = useState<PredictionResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleAnalyze = async (text: string) => {
    setLoading(true);
    setError(null);
    try {
      const prediction = await predictPersonality(text);
      setResult(prediction);
    } catch (err) {
      console.error(err);
      setError('An error occurred during prediction. Please try again with different or more text.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col">
      <Header />
      
      <main className="flex-grow max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12 w-full">
        <div className="grid lg:grid-cols-12 gap-12">
          
          <div className="lg:col-span-5 space-y-8">
            <section>
              <h2 className="text-3xl font-extrabold text-slate-900 tracking-tight mb-4">
                Personality Prediction via Transformer Embeddings
              </h2>
              <p className="text-lg text-slate-600 leading-relaxed">
                Unlock deeper self-understanding using state-of-the-art Deep Learning. This platform implements the research on 
                <span className="text-indigo-600 font-semibold"> Hybrid BERT+Bi-LSTM </span> architectures to predict MBTI traits from your writing.
              </p>
            </section>

            <Predictor onAnalyze={handleAnalyze} isLoading={loading} />

            {error && (
              <div className="p-4 bg-red-50 border border-red-100 rounded-xl flex gap-3 items-start animate-in fade-in zoom-in duration-300">
                <svg className="w-5 h-5 text-red-500 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
                <div>
                  <h4 className="text-sm font-bold text-red-900">Analysis Error</h4>
                  <p className="text-xs text-red-700">{error}</p>
                </div>
              </div>
            )}

            <section className="bg-slate-900 rounded-2xl p-6 text-white overflow-hidden relative shadow-2xl">
              <div className="relative z-10">
                <h3 className="text-xl font-bold mb-2">Research Background</h3>
                <p className="text-slate-400 text-sm leading-relaxed mb-4">
                  Traditional personality testing relies on questionnaires prone to bias. Our approach leverages BERT for contextual embeddings and Bi-LSTM for modeling sequential dependencies in language, providing a passive, data-driven alternative.
                </p>
                <div className="flex items-center gap-4">
                  <div className="flex -space-x-2">
                    <img src="https://picsum.photos/seed/user1/32/32" className="w-8 h-8 rounded-full border-2 border-slate-900" alt="Author" />
                    <img src="https://picsum.photos/seed/user2/32/32" className="w-8 h-8 rounded-full border-2 border-slate-900" alt="Author" />
                    <img src="https://picsum.photos/seed/user3/32/32" className="w-8 h-8 rounded-full border-2 border-slate-900" alt="Author" />
                  </div>
                  <span className="text-xs text-slate-500 font-medium">Research by Chunduri Raghavendra et al.</span>
                </div>
              </div>
              <div className="absolute top-0 right-0 w-32 h-32 bg-indigo-600/10 blur-3xl -mr-16 -mt-16 rounded-full"></div>
            </section>
          </div>

          <div className="lg:col-span-7">
            {result ? (
              <Results result={result} />
            ) : (
              <div className="h-full min-h-[500px] border-2 border-dashed border-slate-200 rounded-3xl flex flex-col items-center justify-center text-slate-400 p-8 text-center bg-slate-50/50">
                <div className="w-20 h-20 bg-white rounded-2xl shadow-sm border border-slate-100 flex items-center justify-center mb-6">
                  <svg className="w-10 h-10 text-slate-200" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.628.283a2 2 0 01-1.186.127l-1.312-.188a2 2 0 01-1.023-.547L3.423 9.423a2 2 0 010-2.828l1.586-1.586a2 2 0 012.828 0l2.586 2.586a2 2 0 002.828 0l2.586-2.586a2 2 0 012.828 0l1.586 1.586a2 2 0 010 2.828l-3.001 3.001" />
                  </svg>
                </div>
                <h3 className="text-xl font-semibold text-slate-900 mb-2">No Prediction Yet</h3>
                <p className="max-w-xs mx-auto">
                  Provide a text sample on the left to start the deep semantic analysis and reveal your personality profile.
                </p>
                {loading && (
                  <div className="mt-8 flex flex-col items-center">
                    <div className="flex space-x-2">
                      <div className="w-3 h-3 bg-indigo-600 rounded-full animate-bounce"></div>
                      <div className="w-3 h-3 bg-indigo-600 rounded-full animate-bounce delay-150"></div>
                      <div className="w-3 h-3 bg-indigo-600 rounded-full animate-bounce delay-300"></div>
                    </div>
                    <span className="mt-4 text-sm font-medium text-indigo-600 animate-pulse">Running Transformer+Bi-LSTM Model...</span>
                  </div>
                )}
              </div>
            )}
          </div>
          
        </div>
      </main>

      <footer className="bg-white border-t border-slate-200 py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <p className="text-slate-500 text-sm mb-4">
            &copy; {new Date().getFullYear()} Persona-AI Platform. Built based on "Personality Trait Prediction from Text Using Transformer Embeddings and Deep Sequence Modeling Techniques".
          </p>
          <div className="flex justify-center space-x-6">
            <a href="#" className="text-slate-400 hover:text-indigo-600 transition-colors">Privacy Policy</a>
            <a href="#" className="text-slate-400 hover:text-indigo-600 transition-colors">Documentation</a>
            <a href="#" className="text-slate-400 hover:text-indigo-600 transition-colors">Contact Authors</a>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default App;
