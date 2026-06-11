// Author: Nehan Pathan

const greet = (name: string): string => {
  return `Hello, ${name}! Welcome to TypeScript 🎉`;
};

const add = (a: number, b: number): number => {
  return a + b;
};

const names: string[] = ["Nehan", "Alice", "Bob"];

// Greet each person
names.forEach((name) => {
  console.log(greet(name));
});

// Simple arithmetic
const result = add(10, 25);
console.log(`10 + 25 = ${result}`);

// Object example
interface User {
  id: number;
  name: string;
  email: string;
}

const user: User = {
  id: 1,
  name: "Nehan Pathan",
  email: "pathannehan28@gmail.com",
};

console.log(`User: ${user.name} | Email: ${user.email}`);
