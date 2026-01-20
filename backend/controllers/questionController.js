const Question = require('../models/Question');

// Get all questions with filters
exports.getQuestions = async (req, res) => {
  try {
    const { category, difficulty, company } = req.query;
    const filter = {};

    if (category) filter.category = category;
    if (difficulty) filter.difficulty = difficulty;
    if (company) filter.company = company;

    const questions = await Question.find(filter).sort({ createdAt: -1 });
    res.json({ questions });
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
};

// Get question by ID
exports.getQuestionById = async (req, res) => {
  try {
    const question = await Question.findById(req.params.id);
    if (!question) {
      return res.status(404).json({ message: 'Question not found' });
    }
    res.json({ question });
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
};

// Get random question
exports.getRandomQuestion = async (req, res) => {
  try {
    const { category, difficulty } = req.query;
    const filter = {};

    if (category) filter.category = category;
    if (difficulty) filter.difficulty = difficulty;

    const count = await Question.countDocuments(filter);
    const random = Math.floor(Math.random() * count);
    const question = await Question.findOne(filter).skip(random);

    if (!question) {
      return res.status(404).json({ message: 'No questions found' });
    }

    res.json({ question });
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
};

// Create question (admin)
exports.createQuestion = async (req, res) => {
  try {
    const question = await Question.create(req.body);
    res.status(201).json({ question });
  } catch (error) {
    res.status(500).json({ message: 'Server error', error: error.message });
  }
};
