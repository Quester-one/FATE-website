#!/usr/bin/env Rscript
# Reproducible survey estimates from the upstream analytic cohort. The cohort
# is rebuilt from raw NHANES files by cohort_build.R; this script recleans
# source BP missing codes before recomputing measures.
options(stringsAsFactors = FALSE)
suppressPackageStartupMessages({ library(survey); library(jsonlite) })
cohort <- read.csv("analytic_cohort.csv", na.strings = c("", "NA"), check.names = FALSE)
bad <- c(7, 9, 77, 99, 777, 999)
for (v in c(paste0("BPXOSY", 1:3), paste0("BPXODI", 1:3))) {
  cohort[[v]][cohort[[v]] %in% bad] <- NA
}
for (i in 1:3) {
  ok <- !is.na(cohort[[paste0("BPXOSY", i)]]) & !is.na(cohort[[paste0("BPXODI", i)]]) &
    cohort[[paste0("BPXOSY", i)]] > cohort[[paste0("BPXODI", i)]]
  cohort[[paste0("BPXOSY", i)]][!ok] <- NA
  cohort[[paste0("BPXODI", i)]][!ok] <- NA
}
cohort$sbp <- rowMeans(cohort[paste0("BPXOSY", 1:3)], na.rm = TRUE)
cohort$dbp <- rowMeans(cohort[paste0("BPXODI", 1:3)], na.rm = TRUE)
cohort$sbp[rowSums(!is.na(cohort[paste0("BPXOSY", 1:3)])) == 0] <- NA
cohort$dbp[rowSums(!is.na(cohort[paste0("BPXODI", 1:3)])) == 0] <- NA
yn <- function(x) ifelse(x == 1, 1, ifelse(x == 2, 0, NA))
cohort$aware <- yn(cohort$BPQ020)
med <- ifelse(cohort$period == "2021-2023", cohort$BPQ150, cohort$BPQ050A)
cohort$treat <- yn(med)
cohort$htn <- ifelse(cohort$sbp >= 130 | cohort$dbp >= 80 | cohort$treat == 1, 1,
  ifelse(cohort$sbp < 130 & cohort$dbp < 80, 0, NA))
cohort$control <- ifelse(cohort$htn == 1 & !is.na(cohort$sbp) & !is.na(cohort$dbp),
  as.integer(cohort$sbp < 130 & cohort$dbp < 80), NA)
cohort$sex_group <- ifelse(cohort$RIAGENDR == 1, "Men", ifelse(cohort$RIAGENDR == 2, "Women", NA))
cohort$age_group <- ifelse(cohort$RIDAGEYR < 40, "18-39", ifelse(cohort$RIDAGEYR < 60, "40-59", "60+"))
options(survey.lonely.psu = "adjust")
std <- c("18-39" = .396579, "40-59" = .371795, "60+" = .231626)
make_design <- function(d) svydesign(ids = ~SDMVPSU, strata = ~SDMVSTRA, weights = ~exam_weight,
  data = d, nest = TRUE)
logit_ci <- function(p, se, df) {
  if (!is.finite(p) || !is.finite(se) || p <= 0 || p >= 1) {
    crit <- qt(.975, df)
    return(c(max(0, p - crit * se), min(1, p + crit * se)))
  }
  crit <- qt(.975, df); lp <- log(p / (1 - p)); sl <- se / (p * (1 - p))
  c(plogis(lp - crit * sl), plogis(lp + crit * sl))
}
get_yx <- function(d, indicator) {
  if (indicator == "prevalence") return(list(y = as.numeric(d$htn == 1), x = as.numeric(!is.na(d$htn))))
  if (indicator == "awareness") return(list(y = as.numeric(d$htn == 1 & d$aware == 1), x = as.numeric(d$htn == 1 & !is.na(d$aware))))
  if (indicator == "treatment") return(list(y = as.numeric(d$htn == 1 & d$treat == 1), x = as.numeric(d$htn == 1 & !is.na(d$treat))))
  list(y = as.numeric(d$htn == 1 & d$control == 1), x = as.numeric(d$htn == 1 & !is.na(d$control)))
}
one <- function(d, indicator, sex, age, adj = FALSE) {
  if (sex != "Total") d <- d[d$sex_group == sex, ]
  if (!adj) d <- d[d$age_group == age, ]
  z <- get_yx(d, indicator)
  if (!adj) {
    d$y <- z$y; d$x <- z$x; des <- make_design(d)
    q <- svyratio(~y, ~x, des, na.rm = TRUE); est <- as.numeric(coef(q)); se <- as.numeric(SE(q))
    ci <- logit_ci(est, se, degf(des)); return(c(estimate_pct = 100 * est, se_pct = 100 * se, ci_low_pct = 100 * ci[1], ci_high_pct = 100 * ci[2], numerator_unweighted = sum(d$y[d$x == 1]), denominator_unweighted = sum(d$x), numerator_weighted = sum(weights(des) * d$y), denominator_weighted = sum(weights(des) * d$x), design_df = degf(des)))
  }
  parts <- lapply(names(std), function(a) {
    dd <- d[d$age_group == a, ]; zz <- get_yx(dd, indicator); dd$y <- zz$y; dd$x <- zz$x
    svyratio(~y, ~x, make_design(dd), na.rm = TRUE)
  })
  pp <- vapply(parts, function(q) as.numeric(coef(q)), numeric(1)); est <- sum(std * pp)
  # Refit a standardized pseudo-outcome to retain covariance across age bands.
  d$z <- 0
  for (a in names(std)) { dd <- d[d$age_group == a, ]; zz <- get_yx(dd, indicator); den <- sum(dd$exam_weight * zz$x); p <- pp[a]; d$z[d$age_group == a] <- std[a] * (zz$y - p * zz$x) / den }
  vz <- svymean(~z, make_design(d), na.rm = TRUE); se <- as.numeric(SE(vz)); ci <- logit_ci(est, se, degf(make_design(d)))
  c(estimate_pct = 100 * est, se_pct = 100 * se, ci_low_pct = 100 * ci[1], ci_high_pct = 100 * ci[2], numerator_unweighted = sum(unlist(lapply(names(std), function(a) { dd <- d[d$age_group == a, ]; get_yx(dd, indicator)$y }))), denominator_unweighted = sum(unlist(lapply(names(std), function(a) { dd <- d[d$age_group == a, ]; get_yx(dd, indicator)$x }))), numerator_weighted = NA, denominator_weighted = NA, design_df = degf(make_design(d)))
}

# Generate the publication table. The y/x indicators use zero for observed
# denominator records and NA only for records excluded from that denominator.
indicators <- c("prevalence", "awareness", "treatment", "control")
sexes <- c("Total", "Men", "Women")
current_ages <- c("18 years and over", "18-39", "40-59", "60+")
historical_ages <- "18 years and over"
rows <- list(); k <- 0
for (period in unique(cohort$period)) for (indicator in indicators) for (sex in sexes) {
  ages <- if (period == "2021-2023") current_ages else historical_ages
  for (age in ages) {
    d <- cohort[cohort$period == period, ]
    r <- one(d, indicator, sex, age, age == "18 years and over")
    k <- k + 1
    rows[[k]] <- data.frame(output_type = "estimate", survey_period = period,
      comparison_period = "", indicator = indicator, sex_group = sex,
      age_group = age, age_adjusted = age == "18 years and over",
      estimate_pct = r["estimate_pct"], se_pct = r["se_pct"],
      ci_low_pct = r["ci_low_pct"], ci_high_pct = r["ci_high_pct"],
      numerator_unweighted = r["numerator_unweighted"],
      denominator_unweighted = r["denominator_unweighted"],
      numerator_weighted = r["numerator_weighted"],
      denominator_weighted = r["denominator_weighted"],
      design_df = r["design_df"], suppression = "report",
      ci_width_pct = r["ci_high_pct"] - r["ci_low_pct"], relative_ci_width_pct = 100 * (r["ci_high_pct"] - r["ci_low_pct"]) / r["estimate_pct"],
      difference_pct = NA, difference_se_pct = NA, difference_ci_low_pct = NA,
      difference_ci_high_pct = NA, p_value = NA, weight_field = "exam_weight",
      design_variables = "SDMVSTRA,SDMVPSU", stringsAsFactors = FALSE)
  }
}
out <- do.call(rbind, rows)
out$ci_width_pct <- out$ci_high_pct - out$ci_low_pct
out$relative_ci_width_pct <- 100 * out$ci_width_pct / out$estimate_pct
out$suppression_reason <- ifelse(out$denominator_unweighted < 30, "unweighted denominator <30", "")
out$suppression <- ifelse(out$suppression_reason != "", "suppressed", "report")
for (indicator in c("awareness", "treatment", "control")) for (sex in sexes) {
  cc <- out[out$indicator == indicator & out$sex_group == sex & out$age_group == "18 years and over" & out$survey_period == "2021-2023", ]
  hh <- out[out$indicator == indicator & out$sex_group == sex & out$age_group == "2017-March 2020", ]
  # The historical period is age adjusted and has one overall row per sex.
  if (nrow(hh) == 0) hh <- out[out$indicator == indicator & out$sex_group == sex & out$age_group == "18 years and over" & out$survey_period == "2017-March 2020", ]
  dd <- cc$estimate_pct - hh$estimate_pct
  ss <- sqrt(cc$se_pct^2 + hh$se_pct^2); df <- min(cc$design_df, hh$design_df)
  k <- k + 1
  rows[[k]] <- data.frame(output_type = "historical_comparison",
    survey_period = "2021-2023 minus 2017-March 2020",
    comparison_period = "2017-March 2020 vs 2021-2023", indicator = indicator,
    sex_group = sex, age_group = "18 years and over", age_adjusted = TRUE,
    estimate_pct = NA, se_pct = NA, ci_low_pct = NA, ci_high_pct = NA,
    numerator_unweighted = NA, denominator_unweighted = NA,
    numerator_weighted = NA, denominator_weighted = NA, design_df = df,
    suppression = "report", suppression_reason = "", weight_field = "period-specific exam_weight",
    design_variables = "SDMVSTRA,SDMVPSU", ci_width_pct = NA,
    relative_ci_width_pct = NA, difference_pct = dd, difference_se_pct = ss,
    difference_ci_low_pct = dd - qt(.975, df) * ss,
    difference_ci_high_pct = dd + qt(.975, df) * ss,
    p_value = 2 * pt(-abs(dd / ss), df), stringsAsFactors = FALSE)
}
out <- do.call(rbind, rows)
write.csv(out, "estimates.csv", row.names = FALSE, na = "")
