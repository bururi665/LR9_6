package main

import (
	"encoding/json"
	"fmt"
	"os"
	"strings"
	"unicode"
)

type Input struct {
	Text string `json:"text"`
}

type Output struct {
	Total  int            `json:"total"`
	Unique int            `json:"unique"`
	Freq   map[string]int `json:"freq"`
}

func compute(in Input) Output {
	freq := map[string]int{}
	total := 0
	for _, w := range strings.FieldsFunc(strings.ToLower(in.Text), func(r rune) bool {
		return !unicode.IsLetter(r) && !unicode.IsDigit(r)
	}) {
		freq[w]++
		total++
	}
	return Output{Total: total, Unique: len(freq), Freq: freq}
}

func main() {
	var in Input
	if err := json.NewDecoder(os.Stdin).Decode(&in); err != nil {
		fmt.Fprintln(os.Stderr, "bad input:", err)
		os.Exit(1)
	}
	if err := json.NewEncoder(os.Stdout).Encode(compute(in)); err != nil {
		fmt.Fprintln(os.Stderr, "encode:", err)
		os.Exit(1)
	}
}
