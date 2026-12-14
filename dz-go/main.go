package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"io/fs"
	"os"
	"path/filepath"
	"sort"
	"strings"
)

// Entry описывает обычный файл. Путь относительно корня переносим между ОС.
type Entry struct {
	Path  string `json:"path"`
	Bytes int64  `json:"bytes"`
}

type Group struct {
	Extension string `json:"extension"`
	Count     int    `json:"count"`
	Bytes     int64  `json:"bytes"`
}

type Report struct {
	Files      []Entry `json:"files"`
	Groups     []Group `json:"groups"`
	TotalBytes int64   `json:"total_bytes"`
}

// scan не открывает содержимое файлов, не меняет каталог и не проходит по ссылкам.
func scan(root string) (Report, error) {
	out := Report{Files: []Entry{}, Groups: []Group{}}
	info, err := os.Lstat(root)
	if err != nil {
		return out, err
	}
	if !info.IsDir() {
		return out, fmt.Errorf("ожидался каталог: %s", root)
	}

	groups := map[string]Group{}
	err = filepath.WalkDir(root, func(path string, d fs.DirEntry, walkErr error) error {
		// При ошибке обхода не выдаём неполный отчёт как успешный.
		if walkErr != nil {
			return walkErr
		}
		if d.IsDir() || d.Type()&fs.ModeSymlink != 0 {
			return nil
		}
		info, err := d.Info()
		if err != nil {
			return err
		}
		if !info.Mode().IsRegular() {
			return nil
		}
		rel, err := filepath.Rel(root, path)
		if err != nil {
			return err
		}

		ext := strings.ToLower(filepath.Ext(d.Name()))
		// Единственная ведущая точка у .gitignore не означает расширение.
		if ext == "" || ext == "." || (ext == strings.ToLower(d.Name()) && ext[0] == '.') {
			ext = "(без расширения)"
		}
		size := info.Size()
		out.Files = append(out.Files, Entry{filepath.ToSlash(rel), size})
		out.TotalBytes += size
		g := groups[ext]
		g.Extension, g.Count, g.Bytes = ext, g.Count+1, g.Bytes+size
		groups[ext] = g
		return nil
	})
	if err != nil {
		return Report{}, err
	}
	// Срезы сортируются явно: порядок обхода map не гарантирован.
	for _, g := range groups {
		out.Groups = append(out.Groups, g)
	}
	sort.Slice(out.Groups, func(i, j int) bool { return out.Groups[i].Extension < out.Groups[j].Extension })
	sort.Slice(out.Files, func(i, j int) bool { return out.Files[i].Path < out.Files[j].Path })
	return out, nil
}

// Потоки ввода вывода передаются явно, чтобы тестировать CLI без запуска процесса.
func run(args []string, out, errOut io.Writer) int {
	flags := flag.NewFlagSet("asset-index", flag.ContinueOnError)
	flags.SetOutput(errOut)
	asJSON := flags.Bool("json", false, "вывести список файлов и сводку в JSON")
	flags.Usage = func() {
		fmt.Fprintln(errOut, "Использование: asset-index [-json] КАТАЛОГ")
		flags.PrintDefaults()
	}
	if err := flags.Parse(args); err != nil {
		if errors.Is(err, flag.ErrHelp) {
			return 0
		}
		return 2
	}
	if flags.NArg() != 1 {
		flags.Usage()
		return 2
	}
	report, err := scan(flags.Arg(0))
	if err != nil {
		fmt.Fprintln(errOut, "Ошибка:", err)
		return 1
	}
	if *asJSON {
		encoder := json.NewEncoder(out)
		encoder.SetIndent("", "  ")
		if err := encoder.Encode(report); err != nil {
			fmt.Fprintln(errOut, "Ошибка записи:", err)
			return 1
		}
		return 0
	}
	if _, err := fmt.Fprintf(out, "Файлов: %d; всего: %d Б\n", len(report.Files), report.TotalBytes); err != nil {
		fmt.Fprintln(errOut, "Ошибка записи:", err)
		return 1
	}
	for _, g := range report.Groups {
		if _, err := fmt.Fprintf(out, "%s: %d файл(ов), %d Б\n", g.Extension, g.Count, g.Bytes); err != nil {
			fmt.Fprintln(errOut, "Ошибка записи:", err)
			return 1
		}
	}
	return 0
}

func main() {
	os.Exit(run(os.Args[1:], os.Stdout, os.Stderr))
}
