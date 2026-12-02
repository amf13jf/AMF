import { Sidebar } from "@/components/sidebar";
import { supabaseConfigured } from "@/lib/supabase/config";

/** Casca no estilo ClickUp: barra lateral fixa e área de trabalho à direita. */
export default function AppLayout({ children }: LayoutProps<"/">) {
  return (
    <div className="flex h-dvh overflow-hidden">
      <Sidebar demo={!supabaseConfigured} />
      <div className="flex min-w-0 flex-1 flex-col">{children}</div>
    </div>
  );
}
