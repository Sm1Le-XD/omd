from collections import Counter
from math import log

TRAIN_CORPUS = [
    'Марс сигнал сигнал',
    'Марс пыль',
    'Марс сигнал антенна',
]

CHECK_CORPUS = [
    'СИГНАЛ шум сигнал',
    'антенна пыль',
    'марс марс марс',
    'комета',
    '',
]


class CountVectorizer:
    """Считает вхождения слов или биграмм в каждом тексте"""

    def __init__(self, lowercase=True, ngram_size=1):
        self.lowercase = lowercase
        self.ngram_size = ngram_size
        self._vocabulary = {}

    @property
    def vocabulary(self):
        return self._vocabulary

    @vocabulary.setter
    def vocabulary(self, words):
        if sorted(words.values()) != list(range(len(words))):
            raise ValueError('Индексы должны идти подряд с нуля')
        self._vocabulary = words.copy()

    @vocabulary.deleter
    def vocabulary(self):
        self._vocabulary = {}

    def add_word(self, word):
        if word not in self.vocabulary:
            self.vocabulary[word] = len(self.vocabulary)
        return self.vocabulary[word]

    def tokenize(self, text):
        if self.lowercase:
            text = text.lower()
        words = text.split()
        if self.ngram_size == 1:
            return words

        size = self.ngram_size
        return [
            ' '.join(words[start:start + size])
            for start in range(len(words) - size + 1)
        ]

    def fit(self, corpus):
        # Сохраняем старый словарь, если в новых текстах нет слов
        documents = [self.tokenize(text) for text in corpus]
        if not any(documents):
            raise ValueError('В корпусе нет слов для обучения')

        self.vocabulary = {}
        for tokens in documents:
            for token in tokens:
                self.add_word(token)
        return self

    def transform(self, corpus):
        if not self.vocabulary:
            raise RuntimeError('Сначала обучите векторизатор')

        matrix = []
        for text in corpus:
            counts = [0] * len(self.vocabulary)
            for token in self.tokenize(text):
                if token in self.vocabulary:
                    counts[self.vocabulary[token]] += 1
            matrix.append(counts)
        return matrix

    def get_feature_names(self):
        return sorted(self.vocabulary, key=self.vocabulary.get)

    def fit_transform(self, corpus):
        return self.fit(corpus).transform(corpus)

    def to_dict(self):
        return {
            'lowercase': self.lowercase,
            'ngram_size': self.ngram_size,
            'vocabulary': self.vocabulary.copy(),
        }

    @classmethod
    def from_dict(cls, state):
        model = cls(
            lowercase=state['lowercase'],
            ngram_size=state['ngram_size'],
        )
        model.vocabulary = state['vocabulary']
        return model


class BinaryVectorizer(CountVectorizer):
    """Отмечает наличие слова независимо от числа повторов"""

    def transform(self, corpus):
        matrix = super().transform(corpus)
        return [[int(count > 0) for count in row] for row in matrix]


class TfidfVectorizer(CountVectorizer):
    """Вычисляет частоты слов с учётом их редкости в корпусе"""

    def __init__(self, lowercase=True, use_idf=True, ngram_size=1):
        super().__init__(lowercase, ngram_size)
        self.use_idf = use_idf
        self._idf = []

    @classmethod
    def from_config(cls, config):
        return cls(
            lowercase=config.get('lowercase', True),
            use_idf=config.get('use_idf', True),
        )

    @property
    def idf(self):
        return self._idf.copy()

    def fit(self, corpus):
        super().fit(corpus)
        self._idf = []
        if self.use_idf:
            # В каждом тексте учитываем слово только один раз
            document_counts = Counter()
            for text in corpus:
                document_counts.update(set(self.tokenize(text)))
            self._idf = [
                log((len(corpus) + 1) / (document_counts[word] + 1)) + 1
                for word in self.get_feature_names()
            ]
        return self

    def transform(self, corpus):
        matrix = super().transform(corpus)
        for row in matrix:
            # В длину текста входят только знакомые слова
            length = sum(row)
            if length == 0:
                continue
            for index, count in enumerate(row):
                row[index] = count / length
                if self.use_idf:
                    row[index] *= self._idf[index]
        return matrix

    def to_dict(self):
        state = super().to_dict()
        state['use_idf'] = self.use_idf
        state['idf'] = self.idf
        return state

    @classmethod
    def from_dict(cls, state):
        model = super().from_dict(state)
        model.use_idf = state['use_idf']
        model._idf = state['idf'].copy()
        return model


class KeywordExtractor:
    """Выбирает слова с наибольшими положительными весами"""

    def __init__(self, vectorizer, top_n=3):
        self.vectorizer = vectorizer
        self.top_n = top_n

    @property
    def top_n(self):
        return self._top_n

    @top_n.setter
    def top_n(self, value):
        if type(value) is not int or value <= 0:
            raise ValueError('top_n должен быть целым числом больше нуля')
        self._top_n = value

    def fit(self, corpus):
        self.vectorizer.fit(corpus)
        return self

    def extract(self, corpus):
        words = self.vectorizer.get_feature_names()
        results = []
        for row in self.vectorizer.transform(corpus):
            keywords = [
                (word, weight)
                for word, weight in zip(words, row)
                if weight > 0
            ]
            # При равных весах сортируем слова по алфавиту
            keywords.sort(key=lambda pair: (-pair[1], pair[0]))
            results.append(keywords[:self.top_n])
        return results


def demo():
    print('1. Веса TF-IDF')
    tfidf = TfidfVectorizer.from_config({})
    train_matrix = tfidf.fit_transform(TRAIN_CORPUS)
    print('Слова:', tfidf.get_feature_names())
    weights = tfidf.idf
    print('IDF:', weights)
    print('Обучающие тексты:', train_matrix)
    print('Проверочные тексты:', tfidf.transform(CHECK_CORPUS))

    # Очистка копии, не меняет веса модели
    weights.clear()
    print('IDF после очистки копии:', tfidf.idf)

    print('\n2. Настройки и повторное обучение')
    # Различаем регистр и считаем только частоты
    tf = TfidfVectorizer.from_config({'lowercase': False, 'use_idf': False})
    tf_matrix = tf.fit_transform(['Марс марс', 'МАРС сигнал'])
    print('Слова:', tf.get_feature_names())
    print('IDF:', tf.idf)
    print('TF:', tf_matrix)

    # После нового обучения слово «Марс» больше не входит в словарь
    tfidf.fit(['Венера облака'])
    print('Новый словарь:', tfidf.get_feature_names())
    print('Новые IDF:', tfidf.idf)
    print('TF-IDF:', tfidf.transform(['Марс Венера облака']))

    print('\n3. Ключевые слова')
    extractor = KeywordExtractor(tfidf, top_n=2)
    extractor.fit(TRAIN_CORPUS)
    print('До двух слов:', extractor.extract(CHECK_CORPUS))

    # Меняем число слов без повторного обучения
    extractor.top_n = 1
    print('До одного слова:', extractor.extract(CHECK_CORPUS))
    try:
        extractor.top_n = 0
    except ValueError as error:
        print('Ошибка при top_n = 0:', error)


if __name__ == '__main__':
    demo()
