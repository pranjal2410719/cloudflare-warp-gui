// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>

import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
