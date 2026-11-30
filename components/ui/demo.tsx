// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>

"use client";

import ArrowFillButton from "@/components/ui/arrow-fill-button";

export default function ArrowFillButtonDemo() {
  return (
    <div className="flex min-h-64 w-full items-center justify-center p-12">
      <ArrowFillButton
        btnText="Hover me"
        href="https://vault.hyperiux.com"
        onClick={(event) => event.preventDefault()}
      />
    </div>
  );
}
