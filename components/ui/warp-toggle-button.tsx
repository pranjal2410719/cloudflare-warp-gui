// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>

"use client";

import { useState } from "react";
import ArrowFillButton from "@/components/ui/arrow-fill-button";

export interface WarpToggleButtonProps {
  initialConnected?: boolean;
  onToggle?: (connected: boolean) => void;
}

export default function WarpToggleButton({
  initialConnected = false,
  onToggle,
}: WarpToggleButtonProps) {
  const [isConnected, setIsConnected] = useState(initialConnected);

  const handleClick = (e: React.MouseEvent<HTMLAnchorElement>) => {
    e.preventDefault();
    const nextState = !isConnected;
    setIsConnected(nextState);
    onToggle?.(nextState);
  };

  return (
    <div className="flex flex-col items-center gap-4 p-6 rounded-2xl bg-black/5 dark:bg-white/5 border border-black/10 dark:border-white/10 backdrop-blur-md">
      <div className="text-sm font-semibold tracking-wide uppercase text-neutral-500">
        WARP Status:{" "}
        <span className={isConnected ? "text-orange-500 font-bold" : "text-neutral-400"}>
          {isConnected ? "Connected" : "Disconnected"}
        </span>
      </div>

      <ArrowFillButton
        btnText={isConnected ? "Disconnect WARP" : "Connect to WARP"}
        bgColor={isConnected ? "#333333" : "#F6821F"}
        textColor="#ffffff"
        fillBgColor="#ffffff"
        fillTextColor={isConnected ? "#111111" : "#F6821F"}
        hoverFillBgColor="#ffffff"
        hoverFillTextColor={isConnected ? "#111111" : "#F6821F"}
        onClick={handleClick}
        className="text-base px-8 py-4 shadow-lg hover:shadow-orange-500/20 transition-shadow"
      />
    </div>
  );
}
