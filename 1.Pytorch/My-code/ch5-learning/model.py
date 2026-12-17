import torch
import math

# Now first let's get the data
# t_c is a list of values of temperature in Celcius and t_u values are unknown units.
#

t_c = [0.5, 14.0, 15.0, 28.0, 11.0, 8.0, 3.0, -4.0, 6.0, 13.0, 21.0]
t_u = [35.7, 55.9, 58.2, 81.9, 56.3, 48.9, 33.9, 21.8, 48.4, 60.4, 68.4]

c_tensor = torch.tensor(t_c)
u_tensor = torch.tensor(t_u)

print(len(u_tensor))

# now we need to define a model to predict

def model(w,x,b):
    return w * x + b


# Let's try to predict using random number

w = 1.0
b = 0.0

pred = model(w,u_tensor,b)

# Now we need a function to see how correct or incorrect our perdicition is
# So basically we need a loss function

def loss(y,pred):
    total_loss = 0
    for i in range(len(t_c)):
        current_loss = abs(pred[i] - y[i])
        total_loss += (current_loss ** 2)
    total_loss /= len(t_c)
    return total_loss


# losses = loss(c_tensor, pred)
# print(losses)
# print(type(losses))
# print(losses.shape)
# print(losses.size())
epochs = 10000
alpha = 0.01
# alpha = 0.0001
x = 0.1 * u_tensor
w_grad = 0
b_grad = 0

for i in range(epochs):
    current_prediction = model(w,x,b)
    current_loss = loss(c_tensor,current_prediction)
    dL_dw = ( 2 * (w*x + b - c_tensor) * x)
    dL_dw = dL_dw.mean()
    dL_db = ( 2 * (w*x + b - c_tensor))
    dL_db = dL_db.mean()
    w = w - alpha * dL_dw
    b = b - alpha * dL_db
    # print("w=", dL_dw)
    w_grad = dL_dw
    b_grad = dL_db

    if(i % 100 == 0):
        print(current_loss)


print(w,b)
print(w_grad, b_grad)
