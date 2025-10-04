-- Keep a log of any SQL queries you execute as you solve the mystery.
SELECT description FROM crime_scene_reports WHERE day = 28 AND month = 7 AND street = 'Humphrey Street';
--Gives me more information about the crime including where exactly and what time the crime happened.
SELECT name, transcript FROM interviews WHERE day = 28 AND month = 7 AND year = 2024;
--get more information about the thief from the witnesses
SELECT activity, license_plate FROM bakery_security_logs WHERE year = 2024 AND month = 7 AND day = 28 AND hour = 10 AND minute BETWEEN 15 AND 25;
--Get the license plate of the thief.
SELECT name, phone_number FROM people WHERE license_plate = 'license plate';
--Get information on all of the suspects useing their license plate numbers.
SELECT caller, receiver FROM phone_calls WHERE year = 2024 AND month = 7 AND day = 28 AND duration < 60;
--Get the numbers of the possible partners of the thief.
SELECT name, passport_number, license_plate FROM people WHERE phone_number = 'phone numbers';
--Get more information on possible thief partners.
SELECT passport_number FROM passengers JOIN flights ON passengers.flight_id = flights.id WHERE year = 2024 AND month = 7 AND day = 29 AND hour = 8 AND minute = 20;
--Check if there was a passport number match on the earliest flight for our suspects.
SELECT account_number FROM bank_accounts JOIN people ON bank_accounts.person_id = people.id WHERE phone_number = 'phone number of suspects';
--Get the bank account number for the suspect.
SELECT account_number, amount FROM atm_transactions WHERE year = 2024 AND month = 7 AND day = 28 AND transaction_type = 'withdraw' AND atm_location = 'Leggett Street';
--Check if one of our suspect's account numbers match one of our witnesses statements which was withdrew money from atm at Leggett Street.
SELECT city FROM airports JOIN flights ON airports.id = flights.destination_airport_id WHERE year = 2024 AND month = 7 AND day = 29 AND hour = 8 AND minute = 20;
--Get the city of the airport that the suspect went to.
