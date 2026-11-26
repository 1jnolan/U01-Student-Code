alert("Welcome to the Contact Us page");

// TASK 4B – Copy your web app's Firebase configuration here ...
// For Firebase JS SDK v7.20.0 and later, measurementId is optional
// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: "AIzaSyAO3qmwdulyT9zaSGW2-nOsAyfd1aX6isY",
  authDomain: "testday3-example-1.firebaseapp.com",
  databaseURL: "https://testday3-example-1-default-rtdb.europe-west1.firebasedatabase.app",
  projectId: "testday3-example-1",
  storageBucket: "testday3-example-1.firebasestorage.app",
  messagingSenderId: "405122833280",
  appId: "1:405122833280:web:d1033be05e157de94bff65",
  measurementId: "G-5PLQVN28D7"
};

// TASK 4C
// Initialize Firebase
firebase.initializeApp(firebaseConfig);

// Retrieve the database handle
const myDBCxn = firebase.database().ref('/contacts');


// Task 2D - Tell JavaScript to call saveContacts when SUBMIT button is clicked
const btn = document.getElementById("submit-data");
btn.addEventListener("click", saveContacts);

// Submit clicked so save the data on Firebase
function saveContacts() {
  //alert("SUBMIT clicked!!!");
 
  // read the data from the email field
  const emailField = document.getElementById("email");
  const emailFieldValue = emailField.value;
  alert(emailFieldValue)

  // reset form
  emailField.value = ''; // clear the field
  emailField.focus(); // set the focus

  // TASK 4D
  // code to save the data to Firebase GOES HERE!
  const data = myDBCxn.push();
  data.set( {email: emailFieldValue
            });

} // end saveContacts


// Task 5B - Code to retrieve and display the data goes here ...
// Task 5B - Code to retrieve and display the data goes here ...
myDBCxn.on("child_added", displayData);

function displayData(data, prevChildKey) {
    const datapoint = data.val();
    document.getElementById("contacts").value += datapoint.email + "\n";
}


// Task 5C - Code to retrieve and display the data in a list goes here ...
// Task 5C - Code to retrieve and display the data in a list goes here ...
myDBCxn.on("child_added", displayDataAsList);

// A handler to display the Firebase data as a list
function displayDataAsList(data, prevChildKey) {

    const datapoint = data.val();
  
    // create a new list item element and set its value to the email address
    const newListItem = document.createElement('li');
    newListItem.innerHTML = datapoint.email;
 
    // append the above list item to the ordered list identified by rows
    const rowList = document.getElementById('rows');
    rowList.appendChild(newListItem);  

}
