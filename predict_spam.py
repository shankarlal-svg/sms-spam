
import joblib

model = joblib.load("spam_model.joblib")

def predict_spam(message):
    prediction = model.predict([message])
    return "Spam" if prediction[0] == 1 else "Not Spam"

if __name__ == "__main__":
    msg = input("Enter your message: ")
    print("Prediction:", predict_spam(msg))
