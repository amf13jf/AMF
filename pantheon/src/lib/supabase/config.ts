export const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL;
export const supabaseKey = process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY;

/** Enquanto o Supabase não estiver configurado, o app roda em modo demonstração. */
export const supabaseConfigured = Boolean(supabaseUrl && supabaseKey);
