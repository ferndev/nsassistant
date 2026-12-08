def predict(visitors, weight, bias):
    hundreds = visitors / 100
    return weight * hundreds + bias

actual = 40
for weight in (30, 40, 50):
    predicted = predict(100, weight, bias=0)
    error = predicted - actual
    print(weight, predicted, error ** 2)
