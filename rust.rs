use std::io;

fn main() {
    let mut name = String::new();

    println!("Podaj imie:");
    io::stdin().read_line(&mut name).unwrap();

    let mut age_input = String::new();

    println!("Podaj wiek:");
    io::stdin().read_line(&mut age_input).unwrap();

    let age: u32 = age_input.trim().parse().expect("Podaj liczbe!");

    let birth_year = 2026 - age;

    println!("\nCzesc, {}!", name.trim());
    println!("Masz {} lat.", age);
    println!("Twoj przyblizony rocznik: {}", birth_year);
}
