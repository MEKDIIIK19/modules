
use std::io::{self, BufRead};

fn parse(text: &str) -> Option<i32> {
    text.trim().parse::<i32>().ok()
}

fn main() {
    let stdin = io::stdin();

    for line in stdin.lock().lines().take(2) {
        let line = line.expect("Failed to read input");

        match parse(&line) {
            Some(n) => println!("{}", n * 2),
            None => println!("Not a number"),
        }
    }
}

