'use strict';
// Passwords people pick most often, for server/validate.js. Every password must be at least 12 characters,
// which already rules out most of the well-known lists, so this covers what is left: common words and
// keyboard rows dressed up with digits or symbols ("Password2024!", "qwertyuiop12"), and a few long favourites.
// Lower case; BASES are letters only and are compared with the letters of a password.

const BASES = new Set([
  // the word "password" and friends, in the site's languages
  'password', 'passw', 'passwd', 'pass', 'passwort', 'motdepasse', 'contraseña', 'contrasena', 'clave', 'secreto',
  'пароль', 'parol', 'secret', 'changeme', 'default', 'letmein', 'trustno', 'welcome', 'bienvenido', 'bienvenida',
  'admin', 'administrator', 'administrador', 'root', 'user', 'usuario', 'guest', 'login', 'test', 'prueba', 'demo',
  // keyboard rows and runs (English, Spanish and Ukrainian layouts)
  'qwerty', 'qwertz', 'azerty', 'qwertyuiop', 'qwertyuiopasdfghjkl', 'asdfgh', 'asdfghjkl', 'asdfghjklñ', 'zxcvbn', 'zxcvbnm',
  'qazwsx', 'qazwsxedc', 'qazwsxedcrfv', 'wsxedc', 'qweasd', 'qweasdzxc', 'qwe', 'asd', 'zxc', 'abc', 'abcd', 'abcdef',
  'йцукен', 'йцукенгшщзхї', 'фівапролджє', 'фывапролдж', 'ячсмить', 'ячсмитьбю', 'qwertyu', 'poiuytrewq', 'lkjhgfdsa', 'mnbvcxz',
  // words that top every leaked list
  'iloveyou', 'teamo', 'teqiero', 'loveyou', 'love', 'amor', 'кохання', 'monkey', 'dragon', 'master', 'shadow', 'sunshine',
  'princess', 'princesa', 'football', 'futbol', 'baseball', 'soccer', 'superman', 'batman', 'starwars', 'pokemon',
  'michael', 'jennifer', 'charlie', 'hello', 'hola', 'привіт', 'whatever', 'freedom', 'killer', 'jordan', 'hunter',
  'ranger', 'buster', 'thomas', 'tigger', 'robert', 'harley', 'hockey', 'cheese', 'computer', 'internet',
  'samsung', 'iphone', 'google', 'gmail', 'facebook', 'instagram', 'minecraft', 'fortnite',
  // places and teams people use
  'madrid', 'realmadrid', 'barcelona', 'barca', 'fcbarcelona', 'atletico', 'sevilla', 'valencia', 'betis', 'españa', 'espana',
  'spain', 'ukraine', 'ukraina', 'україна', 'kyiv', 'київ', 'slavaukraini', 'славаукраїні',
  // this site and the exam
  'dgt', 'studydesk', 'dgtstudydesk', 'carnet', 'carnetdeconducir', 'conducir', 'permiso', 'autoescuela', 'examen', 'driving', 'exam'
]);

const FULL = new Set([
  '123456789012', '1234567890123', '12345678901234', '123456789123', '123123123123', '123412341234', '111111111111',
  '000000000000', '121212121212', '987654321098', '098765432109', '112233445566', '123456654321', '147258369147',
  '1q2w3e4r5t6y', '1q2w3e4r5t6y7u', '1qaz2wsx3edc', '1qaz2wsx3edc4rfv', 'zaq12wsxcde3', 'q1w2e3r4t5y6', 'a1b2c3d4e5f6',
  'qwerty123456', 'qwertyuiop12', 'qwertyuiop123', 'qwerty123qwerty', 'password1234', 'password12345', 'password123!',
  'iloveyou1234', 'abc123456789', 'abcd12345678', 'abcdefghijkl', 'abcdefgh1234', 'aa12345678aa', 'trustno1trustno1',
  'correcthorsebatterystaple', 'correct horse battery staple', 'thequickbrownfox', 'letmeinletmein'
]);

module.exports = { BASES, FULL };
