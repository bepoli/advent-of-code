args <- commandArgs(trailingOnly = TRUE)
name <- if (length(args) > 0) args[1] else "input.txt"

file_arg <- grep("^--file=", commandArgs(FALSE), value = TRUE)
here <- if (length(file_arg) > 0) {
  dirname(normalizePath(sub("^--file=", "", file_arg[1])))
} else {
  getwd()
}

prod(as.numeric(names(sort(table(readLines(file.path(here, name))),
			   decreasing = TRUE)[1:3])))
prod(as.numeric(names(sort(table(readLines(file.path(here, name))))[1:3])))
