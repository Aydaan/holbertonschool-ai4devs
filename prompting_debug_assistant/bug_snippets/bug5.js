#!/usr/bin/node
// Calculate the total price of cart items.

function calculateTotal (cart) {
  let total = 0;

  for (const item of cart) {
    total += item.price;
  }

  return total.toFixed(2);
}

const cart = [
  { name: 'Notebook', price: '4.50' },
  { name: 'Pen', price: '1.25' },
  { name: 'Folder', price: '2.00' }
];

const total = calculateTotal(cart);
console.log('Total:', total.toFixed(2));#!/usr/bin/node
// Calculate the total price of cart items.

function calculateTotal (cart) {
  let total = 0;

  for (const item of cart) {
    total += item.price;
  }

  return total.toFixed(2);
}

const cart = [
  { name: 'Notebook', price: '4.50' },
  { name: 'Pen', price: '1.25' },
  { name: 'Folder', price: '2.00' }
];

const total = calculateTotal(cart);
console.log('Total:', total.toFixed(2));
