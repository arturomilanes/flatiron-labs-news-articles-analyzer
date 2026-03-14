import unittest
import pythonAssessment


class TestPythonAssesment (unittest.TestCase):
    def test_read_text_file(self):
        print("read_text_file test")
        text = pythonAssessment.read_text_file("News Article for Python Assessment.txt")
        self.assertIsInstance(text, str)

    def test_count_specific_word(self):
        print("count_specific_word test")
        text = pythonAssessment.read_text_file("News Article for Python Assessment.txt")
        word_count = pythonAssessment.count_specific_word(text, "ACME")
        self.assertEqual(word_count, 10)

    def test_identify_most_common_word(self):
        print("identify_most_common_word test")
        text = pythonAssessment.read_text_file("News Article for Python Assessment.txt")
        most_common_word = pythonAssessment.identify_most_common_word(text)
        self.assertEqual(most_common_word, "the")
    
    def test_calculate_average_word_length(self):
        print("calculate_average_word_length test")

        text = pythonAssessment.read_text_file("News Article for Python Assessment.txt")
        average_word_length = pythonAssessment.calculate_average_word_length(text)
        self.assertAlmostEqual(average_word_length, 5.2, places=1)

    def test_count_paragraphs(self):
        print("count_paragraphs test")
        text = pythonAssessment.read_text_file("News Article for Python Assessment.txt")
        paragraph_count = pythonAssessment.count_paragraphs(text)
        self.assertEqual(paragraph_count, 19)

    def test_count_sentences(self):
        print("count_sentences test")
        text = pythonAssessment.read_text_file("News Article for Python Assessment.txt")
        sentence_count = pythonAssessment.count_sentences(text)
        self.assertEqual(sentence_count, 48)

if __name__ == "__main__":
    unittest.main()