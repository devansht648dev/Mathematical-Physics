import random
def estimate_pi(num_samples=1000000):
    inside_circle=0
    for _ in range(num_samples):
        x , y= random.uniform(0,1), random.uniform(0,1)
        if x*x + y*y <=1:
            inside_circle +=1
    return 4* inside_circle / num_samples

if __name__=="__main__":
    pi_value = estimate_pi()
    print(f"Estimated value of pi: {pi_value}")


        