"use client";
import { createBrowserClient } from "@supabase/ssr";
import { supabaseKey, supabaseUrl } from "./config";

/** Cliente Supabase para componentes que rodam no navegador. */
export function createClient() {
  return createBrowserClient(supabaseUrl!, supabaseKey!);
}
