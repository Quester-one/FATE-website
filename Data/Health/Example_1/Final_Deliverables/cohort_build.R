#!/usr/bin/env Rscript

# Rebuild a harmonized adult NHANES hypertension surveillance cohort.
# All input files are the supplied public-use XPT files; no published
# estimates are used.

options(stringsAsFactors = FALSE)

script_file <- commandArgs(trailingOnly = FALSE)
script_file <- sub("^--file=", "", script_file[grepl("^--file=", script_file)])
script_dir <- if (length(script_file)) dirname(normalizePath(script_file, mustWork = TRUE)) else getwd()
if (basename(script_dir) == "") script_dir <- getwd()

data_root <- file.path(script_dir, "data", "health", "nhanes_hypertension")
raw_root <- file.path(data_root, "raw")
out_cohort <- file.path(script_dir, "analytic_cohort.csv")

read_xpt <- function(path) {
  if (!file.exists(path)) stop("Missing input file: ", path)
  as.data.frame(foreign::read.xport(path), stringsAsFactors = FALSE)
}

keep <- function(x, vars) x[, intersect(vars, names(x)), drop = FALSE]

demo_current <- keep(read_xpt(file.path(raw_root, "2021_2023", "DEMO_L.xpt")), c(
  "SEQN", "SDDSRVYR", "RIDSTATR", "RIAGENDR", "RIDAGEYR", "RIDRETH3",
  "WTMEC2YR", "SDMVSTRA", "SDMVPSU"
))
bpxo_current <- keep(read_xpt(file.path(raw_root, "2021_2023", "BPXO_L.xpt")), c(
  "SEQN", "BPAOARM", "BPAOCSZ", "BPXOSY1", "BPXODI1", "BPXOSY2",
  "BPXODI2", "BPXOSY3", "BPXODI3", "BPXOPLS1", "BPXOPLS2", "BPXOPLS3"
))
bpq_current <- keep(read_xpt(file.path(raw_root, "2021_2023", "BPQ_L.xpt")), c(
  "SEQN", "BPQ020", "BPQ030", "BPQ150"
))
rx_current <- keep(read_xpt(file.path(raw_root, "2021_2023", "RXQ_RX_L.xpt")), c(
  "SEQN", "RXQ033", "RXQ050"
))

demo_prior <- keep(read_xpt(file.path(raw_root, "2017_2020", "P_DEMO.xpt")), c(
  "SEQN", "SDDSRVYR", "RIDSTATR", "RIAGENDR", "RIDAGEYR", "RIDRETH3",
  "WTMECPRP", "SDMVSTRA", "SDMVPSU"
))
bpxo_prior <- keep(read_xpt(file.path(raw_root, "2017_2020", "P_BPXO.xpt")), c(
  "SEQN", "BPAOARM", "BPAOCSZ", "BPXOSY1", "BPXODI1", "BPXOSY2",
  "BPXODI2", "BPXOSY3", "BPXODI3", "BPXOPLS1", "BPXOPLS2", "BPXOPLS3"
))
bpq_prior <- keep(read_xpt(file.path(raw_root, "2017_2020", "P_BPQ.xpt")), c(
  "SEQN", "BPQ020", "BPQ030", "BPQ050A"
))

join_one <- function(demo, bpxo, bpq, rx = NULL) {
  for (d in list(demo, bpxo, bpq, rx)) {
    if (is.null(d)) next
    if (anyDuplicated(d$SEQN)) stop("Duplicate SEQN in an input component")
  }
  out <- merge(demo, bpxo, by = "SEQN", all.x = TRUE, sort = FALSE)
  out <- merge(out, bpq, by = "SEQN", all.x = TRUE, sort = FALSE)
  if (!is.null(rx)) out <- merge(out, rx, by = "SEQN", all.x = TRUE, sort = FALSE)
  out
}

current <- join_one(demo_current, bpxo_current, bpq_current, rx_current)
prior <- join_one(demo_prior, bpxo_prior, bpq_prior)
prior$RXQ033 <- NA_real_
prior$RXQ050 <- NA_real_
prior$BPQ150 <- NA_real_

current$period <- "2021-2023"
current$exam_weight <- current$WTMEC2YR
current$bp_medication_raw <- current$BPQ150
current$WTMECPRP <- NA_real_
current$BPQ050A <- NA_real_
prior$period <- "2017-March 2020"
prior$exam_weight <- prior$WTMECPRP
prior$bp_medication_raw <- prior$BPQ050A
prior$WTMEC2YR <- NA_real_

harmonize <- function(d) {
  # The device procedure obtains three readings. A valid paired reading is
  # one with both systolic and diastolic values present; available readings
  # are averaged within person and the number used is retained for QC.
  pair_ok <- sapply(1:3, function(i) {
    !is.na(d[[paste0("BPXOSY", i)]]) & !is.na(d[[paste0("BPXODI", i)]])
  })
  d$bp_readings_n <- rowSums(pair_ok)
  sy <- d[, paste0("BPXOSY", 1:3), drop = FALSE]
  di <- d[, paste0("BPXODI", 1:3), drop = FALSE]
  d$mean_systolic <- rowMeans(sy, na.rm = TRUE)
  d$mean_diastolic <- rowMeans(di, na.rm = TRUE)
  d$mean_systolic[rowSums(!is.na(sy)) == 0] <- NA_real_
  d$mean_diastolic[rowSums(!is.na(di)) == 0] <- NA_real_
  d$bp_measurement_available <- as.integer(d$bp_readings_n > 0)
  d$bp_measurement_complete <- as.integer(d$bp_readings_n == 3)

  yes_no <- function(x) {
    ifelse(is.na(x), NA_integer_, ifelse(x == 1, 1L, ifelse(x == 2, 0L, NA_integer_)))
  }
  d$sex <- ifelse(d$RIAGENDR == 1, "Men", ifelse(d$RIAGENDR == 2, "Women", NA_character_))
  d$age_group <- ifelse(d$RIDAGEYR >= 18 & d$RIDAGEYR <= 39, "18-39",
    ifelse(d$RIDAGEYR <= 59, "40-59", ifelse(d$RIDAGEYR >= 60, "60+", NA_character_)))
  d$awareness <- yes_no(d$BPQ020)
  d$awareness_2plus_visits <- yes_no(d$BPQ030)
  d$treatment <- yes_no(d$bp_medication_raw)

  measured_hbp <- (!is.na(d$mean_systolic) & d$mean_systolic >= 130) |
    (!is.na(d$mean_diastolic) & d$mean_diastolic >= 80)
  observed_below_threshold <- !is.na(d$mean_systolic) &
    !is.na(d$mean_diastolic) & d$mean_systolic < 130 & d$mean_diastolic < 80
  medication_yes <- !is.na(d$treatment) & d$treatment == 1
  # A negative classification requires both BP means. Medication is
  # conditionally skipped for many respondents, so a partial BP record with
  # missing medication remains unknown unless a positive medication response
  # or an elevated BP mean establishes hypertension.
  d$hypertension <- ifelse(measured_hbp | medication_yes, 1L,
    ifelse(observed_below_threshold, 0L, NA_integer_))

  controlled_bp <- !is.na(d$mean_systolic) & !is.na(d$mean_diastolic) &
    d$mean_systolic < 130 & d$mean_diastolic < 80
  d$control <- ifelse(d$hypertension != 1, NA_integer_,
    ifelse(is.na(controlled_bp), NA_integer_, as.integer(controlled_bp)))
  d$control_among_treated <- ifelse(d$hypertension != 1 | d$treatment != 1,
    NA_integer_, ifelse(is.na(controlled_bp), NA_integer_, as.integer(controlled_bp)))
  d
}

current <- harmonize(current)
prior <- harmonize(prior)

cohort <- rbind(current, prior)
cohort <- cohort[cohort$RIDSTATR == 2 & cohort$RIDAGEYR >= 18 &
  !is.na(cohort$exam_weight) & cohort$exam_weight > 0, , drop = FALSE]
cohort$adult_mec_eligible <- 1L
cohort$survey_cycle <- cohort$SDDSRVYR

analytic_fields <- c(
  "period", "survey_cycle", "SEQN", "adult_mec_eligible", "RIDSTATR", "RIAGENDR",
  "sex", "RIDAGEYR", "age_group", "RIDRETH3", "exam_weight", "WTMEC2YR", "WTMECPRP",
  "SDMVSTRA", "SDMVPSU", "BPAOARM", "BPAOCSZ", "BPXOSY1", "BPXODI1", "BPXOSY2",
  "BPXODI2", "BPXOSY3", "BPXODI3", "BPXOPLS1", "BPXOPLS2", "BPXOPLS3", "bp_readings_n",
  "bp_measurement_available", "bp_measurement_complete", "mean_systolic", "mean_diastolic",
  "BPQ020", "BPQ030", "BPQ050A", "BPQ150", "bp_medication_raw", "RXQ033", "RXQ050",
  "awareness", "awareness_2plus_visits", "treatment", "hypertension", "control",
  "control_among_treated"
)
for (v in analytic_fields) if (!v %in% names(cohort)) cohort[[v]] <- NA
cohort <- cohort[, analytic_fields, drop = FALSE]
cohort <- cohort[order(cohort$period, cohort$SEQN), , drop = FALSE]
write.csv(cohort, out_cohort, row.names = FALSE, na = "")
message("Wrote ", nrow(cohort), " rows to ", out_cohort)
