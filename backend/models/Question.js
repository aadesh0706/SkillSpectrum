const mongoose = require('mongoose');

const questionSchema = new mongoose.Schema({
  title: {
    type: String,
    required: true
  },
  description: {
    type: String,
    required: true
  },
  category: {
    type: String,
    enum: ['technical', 'hr', 'aptitude', 'general'],
    required: true
  },
  difficulty: {
    type: String,
    enum: ['beginner', 'intermediate', 'advanced', 'pro'],
    required: true
  },
  type: {
    type: String,
    enum: ['coding', 'mcq', 'behavioral', 'reasoning'],
    required: true
  },
  company: [String],
  expectedApproach: String,
  boilerplateCode: {
    python: String,
    java: String,
    cpp: String,
    javascript: String
  },
  testCases: [{
    input: String,
    expectedOutput: String,
    isHidden: Boolean
  }],
  options: [String], // for MCQ
  correctAnswer: String, // for MCQ
  starMethodGuide: {
    situation: String,
    task: String,
    action: String,
    result: String
  },
  hints: [String],
  timeLimit: Number, // in minutes
  points: {
    type: Number,
    default: 10
  }
}, {
  timestamps: true
});

module.exports = mongoose.model('Question', questionSchema);
