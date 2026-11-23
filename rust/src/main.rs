use std::env;

fn main() {
    let input = env::args().skip(1).collect::<Vec<_>>().join(" ");
    if input.is_empty() {
        eprintln!("usage: textutil <строка>");
        std::process::exit(2);
    }
    println!("{}", textutil::is_palindrome(&input));
}
