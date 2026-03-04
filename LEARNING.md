1. What analogy helped you understand sessions?
I used the "Hotel Key Card" analogy. Logging in is like checking in at the front desk with my ID. Once the hotel (the server) knows who I am, they give me a key card (the session cookie). I don't have to show my ID every time I want to use the elevator or go to the gym; I just swipe my card. The card tells the system exactly which room (data) belongs to me until I "check out" (logout).

2. Why is hashing important?
I learned that hashing is a "one-way" mathematical function. It is important because it protects user data. By storing a hash instead of the actual password, even if my database were stolen, the hackers would only see a scrambled mess of characters. It ensures that even the developer cannot see the users' private passwords, which is the industry standard for security.

3. Challenges & Fixes (The "Absentee" Journey)
The Challenge:
Because I was absent for the lecture, I initially had no idea what "hashing" actually meant. I thought it was just another word for "saving" a password. I was confused why I couldn't just use if password == stored_password. When I first ran my code, I was getting errors because I didn't realize that a hashed password and a plain-text password are two different things that can't be compared directly.