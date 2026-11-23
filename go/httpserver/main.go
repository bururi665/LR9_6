package main

import (
	"encoding/json"
	"log"
	"net/http"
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

func handler(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
		return
	}
	var in Input
	if err := json.NewDecoder(r.Body).Decode(&in); err != nil {
		http.Error(w, "bad json: "+err.Error(), http.StatusBadRequest)
		return
	}
	w.Header().Set("Content-Type", "application/json")
	if err := json.NewEncoder(w).Encode(compute(in)); err != nil {
		log.Println("encode:", err)
	}
}

func newMux() *http.ServeMux {
	mux := http.NewServeMux()
	mux.HandleFunc("/wordcount", handler)
	return mux
}

func main() {
	addr := os.Getenv("ADDR")
	if addr == "" {
		addr = ":8081"
	}
	log.Printf("частоты слов: слушаю %s%s", addr, "/wordcount")
	log.Fatal(http.ListenAndServe(addr, newMux()))
}
