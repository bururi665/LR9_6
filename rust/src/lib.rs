/// Палиндром без учёта регистра, пробелов и знаков препинания.
pub fn is_palindrome(s: &str) -> bool {
    let chars: Vec<char> = s
        .chars()
        .filter(|c| c.is_alphanumeric())
        .flat_map(|c| c.to_lowercase())
        .collect();
    chars.iter().eq(chars.iter().rev())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn detects_palindromes() {
        assert!(is_palindrome("А роза упала на лапу Азора"));
        assert!(is_palindrome("A man, a plan, a canal: Panama"));
        assert!(is_palindrome(""));
    }

    #[test]
    fn rejects_other_strings() {
        assert!(!is_palindrome("hello"));
        assert!(!is_palindrome("слово"));
    }
}
