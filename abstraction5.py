from abc import ABC
from abc import abstractmethod


class Model(ABC):

    @abstractmethod
    def predict(self):
        pass


class ImageModel(Model):

    def predict(self):
        print("Image Prediction")


class TextModel(Model):

    def predict(self):
        print("Text Prediction")


ImageModel().predict()
TextModel().predict()
