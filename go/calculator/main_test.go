package main

import (
	"encoding/json"
	"testing"
)

func TestCompute(t *testing.T) {
	var in Input
	if err := json.Unmarshal([]byte(`{"text":"To be, or not to be"}`), &in); err != nil {
		t.Fatal(err)
	}
	out := compute(in)
	if out.Total != 6 || out.Unique != 4 || out.Freq["to"] != 2 {
		t.Fatalf("unexpected result: %+v", out)
	}
}
