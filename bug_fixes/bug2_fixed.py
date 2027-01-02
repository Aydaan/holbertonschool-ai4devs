#!/usr/bin/node
// Check if a user can register.

function canRegister (age) {
  if (age >= 18) {
    return true;
  }

  return false;
}

function showRegistrationMessage (age) {
  if (canRegister(age)) {
    console.log('You can register.');
  } else {
    console.log('You are not old enough to register.');
  }
}

showRegistrationMessage(18);
showRegistrationMessage(21);
showRegistrationMessage(16);
