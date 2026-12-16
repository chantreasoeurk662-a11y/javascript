let score = [2, 4, 6];

for (let i = 0; i < score.length; i++) {
  // Add loop logic here if needed
}

let scoreMap = score.map((num) => num * 2);
console.log(scoreMap); // [4, 8, 12]

let scoreFilter = score.filter((num) => num <= 4);
console.log(scoreFilter); // [2, 4]

let student = {
  id: 1,
  name: "chan",
  age: 18,
};

console.log(student.id);
console.log(student["id"]);
console.log(student.name);

let { name, age, id } = student;
console.log(name);
console.log(age);
console.log(id);