import streamlit as st

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
    
def main():
    st.title("Factorial Calculator")
    st.write("Enter a non-negative integer to compute its factorial.")
    
    number = st.number_input("Enter a non-negative integer:", min_value=0, step=1)
    
    if st.button("Calculate Factorial"):
        result = factorial(number)
        st.write(f"The factorial of {number} is {result}")

if __name__ == "__main__":
    main()
