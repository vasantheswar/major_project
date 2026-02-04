
import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { PredictionResult } from '../types';

interface ResultsProps {
  result: PredictionResult;
}

const Results: React.FC<ResultsProps> = ({ result }) => {
  const chartData = [
    { name: 'I vs E', val1: result.scores.introversion, val2: result.scores.extraversion, label1: 'Introversion', label2: 'Extraversion' },
    { name: 'S vs N', val1: result.scores.sensing, val2: result.scores.intuition, label1: 'Sensing', label2: 'Intuition' },
    { name: 'T vs F', val1: result.scores.thinking, val2: result.scores.feeling, label1: 'Thinking', label2: 'Feeling' },
    { name: 'J vs P', val1: result.scores.judging, val2: result.scores.perceiving, label1: 'Judging', label2: 'Perceiving' },
  ];

  return (
    <div className="space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-700">
      <div className="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
        <div className="bg-indigo-600 p-8 text-center">
          <p className="text-indigo-100 text-sm font-medium uppercase tracking-widest mb-2">Predicted Personality Type</p>
          <h2 className="text-6xl font-black text-white">{result.personalityType}</h2>
        </div>
        
        <div className="p-6 md:p-8">
          <div className="grid md:grid-cols-2 gap-8">
            <div>
              <h3 className="text-lg font-semibold text-slate-900 mb-6 flex items-center gap-2">
                <svg className="w-5 h-5 text-indigo-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                </svg>
                Dimensional Analysis
              </h3>
              <div className="space-y-6">
                {chartData.map((d) => (
                  <div key={d.name}>
                    <div className="flex justify-between text-xs font-medium text-slate-500 mb-1">
                      <span>{d.label1}</span>
                      <span>{d.label2}</span>
                    </div>
                    <div className="relative h-4 bg-slate-100 rounded-full overflow-hidden flex">
                      <div 
                        className="h-full bg-indigo-500 transition-all duration-1000" 
                        style={{ width: `${d.val1}%` }} 
                      />
                      <div 
                        className="h-full bg-emerald-500 transition-all duration-1000" 
                        style={{ width: `${d.val2}%` }} 
                      />
                    </div>
                    <div className="flex justify-between text-xs font-bold mt-1">
                      <span className="text-indigo-600">{d.val1}%</span>
                      <span className="text-emerald-600">{d.val2}%</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div className="bg-slate-50 rounded-xl p-6 border border-slate-100">
              <h3 className="text-lg font-semibold text-slate-900 mb-4">Deep Semantic Insight</h3>
              <p className="text-slate-600 leading-relaxed italic mb-6">
                "{result.analysis}"
              </p>
              
              <h4 className="text-sm font-bold text-slate-900 uppercase tracking-wider mb-3">Linguistic Markers Identified</h4>
              <div className="flex flex-wrap gap-2">
                {result.linguisticPatterns.map((pattern, idx) => (
                  <span key={idx} className="px-3 py-1 bg-white border border-slate-200 rounded-full text-xs font-medium text-slate-600 shadow-sm">
                    {pattern}
                  </span>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <div className="grid md:grid-cols-3 gap-6">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
          <div className="w-10 h-10 bg-blue-100 text-blue-600 rounded-lg flex items-center justify-center mb-4">
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
            </svg>
          </div>
          <h4 className="font-bold text-slate-900 mb-1">Hybrid Model</h4>
          <p className="text-sm text-slate-500">Combines BERT transformer embeddings with Bi-LSTM temporal sequence modeling.</p>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
          <div className="w-10 h-10 bg-amber-100 text-amber-600 rounded-lg flex items-center justify-center mb-4">
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
          </div>
          <h4 className="font-bold text-slate-900 mb-1">Stylistic Capture</h4>
          <p className="text-sm text-slate-500">Detects subtle stylistic patterns across multiple sentences or paragraphs.</p>
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
          <div className="w-10 h-10 bg-emerald-100 text-emerald-600 rounded-lg flex items-center justify-center mb-4">
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
            </svg>
          </div>
          <h4 className="font-bold text-slate-900 mb-1">Validated Accuracy</h4>
          <p className="text-sm text-slate-500">Outperforms traditional machine learning models (TF-IDF + SVM) by significant margins.</p>
        </div>
      </div>
    </div>
  );
};

export default Results;
