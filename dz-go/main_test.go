package main

import (
	"bytes"
	"encoding/json"
	"os"
	"path/filepath"
	"testing"
)

func writeFixture(t *testing.T, root, name, content string) {
	t.Helper()
	p := filepath.Join(root, name)
	if err := os.MkdirAll(filepath.Dir(p), 0700); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(p, []byte(content), 0600); err != nil {
		t.Fatal(err)
	}
}

func TestScanGroupsAndSorts(t *testing.T) {
	root := t.TempDir()
	writeFixture(t, root, "z.PNG", "abc")
	writeFixture(t, root, "nested/a.png", "12")
	writeFixture(t, root, ".gitignore", "x")
	r, err := scan(root)
	if err != nil || len(r.Groups) != 2 || len(r.Files) != 3 || r.TotalBytes != 6 {
		t.Fatalf("scan: %+v, %v", r, err)
	}
	if r.Groups[1] != (Group{".png", 2, 5}) || r.Files[1].Path != "nested/a.png" || r.Groups[0].Extension != "(без расширения)" {
		t.Fatalf("groups or order: %+v", r)
	}
}

func TestScanSkipsSymlink(t *testing.T) {
	root := t.TempDir()
	target := t.TempDir()
	writeFixture(t, target, "secret.txt", "skip")
	if err := os.Symlink(target, filepath.Join(root, "link")); err != nil {
		t.Skipf("symlinks unavailable: %v", err)
	}
	r, err := scan(root)
	if err != nil || len(r.Files) != 0 {
		t.Fatalf("symlink was traversed: %+v %v", r, err)
	}
}

func TestRunEmptyJSON(t *testing.T) {
	var out, stderr bytes.Buffer
	if code := run([]string{"-json", t.TempDir()}, &out, &stderr); code != 0 {
		t.Fatalf("exit %d: %s", code, &stderr)
	}
	var r Report
	if err := json.Unmarshal(out.Bytes(), &r); err != nil || r.Files == nil || r.Groups == nil || r.TotalBytes != 0 {
		t.Fatalf("expected empty arrays; got %s (%v)", &out, err)
	}
}

func TestRunInvalidInputs(t *testing.T) {
	for _, tc := range []struct {
		args []string
		code int
	}{
		{nil, 2},
		{[]string{"-unknown"}, 2},
		{[]string{filepath.Join(t.TempDir(), "missing")}, 1},
		{[]string{"-h"}, 0},
	} {
		var out, stderr bytes.Buffer
		if code := run(tc.args, &out, &stderr); code != tc.code || out.Len() != 0 || stderr.Len() == 0 {
			t.Errorf("%v: exit %d, stdout %q, stderr %q", tc.args, code, &out, &stderr)
		}
	}
}
