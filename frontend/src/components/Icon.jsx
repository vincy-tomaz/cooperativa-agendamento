import React from "react";
import * as LucideIcons from "lucide-react";

export default function Icon({ name, size = 24, color = "currentColor", ...props }) {
  const LucideIcon = LucideIcons[name];
  if (!LucideIcon) return null;
  return <LucideIcon size={size} color={color} {...props} />;
}
